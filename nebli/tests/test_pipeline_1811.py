import copy
import json
import tempfile
import unittest
import contextlib
import io
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from nebli.contagem_unica import counts
from nebli.relatorio_anking import generate, verify
from nebli import anki_addon


class CountsTests(unittest.TestCase):
    def test_clone_shared_filtered_and_sibling(self):
        decks = {1:'NEBLI',2:'NEBLI::A',3:'NEBLI::B',4:'NEBLI · prova'}
        rows = [(10,100,0,2,0,0,0,' NEBLI::source::nid-7 ','a'),
                (11,101,0,3,0,0,0,' NEBLI::source::nid-7 ','traduzido'),
                (12,100,1,4,2,2,2,' NEBLI::source::nid-7 ','a')]
        out = counts(decks,rows,{4})
        self.assertEqual(out[1],(2,2,1))
        self.assertEqual(out[2],(2,2,1))
        self.assertEqual(out[4],(1,1,0))


class ReportTests(unittest.TestCase):
    def test_shared_content_is_reported_and_requires_reason(self):
        plan = dict(pipeline_versao=18, selection_hash='a',
                    entries=[dict(key='author', origin='Autoral', fields={})],
                    anking_compartilhados=[dict(key='sh-2', src=1, origin='AnKing', fields={'Text':'translated'})])
        with tempfile.TemporaryDirectory() as tmp:
            sources={1:dict(fields={'Text':{'value':'original'}})}
            report=generate(tmp,plan,sources)
            self.assertEqual(report['notas'][0]['key'],'sh-2')
            self.assertFalse(verify(tmp,plan)[0][1])
            generate(tmp,plan,sources,{'sh-2':{'Text':'Tradução para o idioma da aula.'}})
            self.assertTrue(verify(tmp,plan)[0][1])

    def test_missing_reason_stale_and_good(self):
        plan=dict(pipeline_versao=18,selection_hash='a',entries=[dict(key='a',src=1,origin='AnKing',fields={'Text':'new'})])
        sources={1:dict(fields={'Text':{'value':'old'}})}
        with tempfile.TemporaryDirectory() as tmp:
            generate(tmp,plan,sources)
            self.assertFalse(verify(tmp,plan)[0][1])
            generate(tmp,plan,sources,{'a':{'Text':'Tradução fiel do inglês para português.'}})
            self.assertTrue(verify(tmp,plan)[0][1])
            bad=copy.deepcopy(plan);bad['entries'][0]['fields']['Text']='changed'
            self.assertFalse(verify(tmp,bad)[0][1])


class StudyTests(unittest.TestCase):
    def test_random_new_due_reviews_no_suspended(self):
        col=MagicMock()
        col.decks.get.return_value={'name':'NEBLI::UC19'}
        col.decks.all_names_and_ids.return_value=[SimpleNamespace(id=1,name='NEBLI::UC19')]
        col.decks.is_filtered.return_value=False
        col.find_cards.return_value=[1,2]
        mw=SimpleNamespace(pm=SimpleNamespace(profileFolder=lambda:'/tmp'),moveToState=MagicMock())
        anki_addon.study_deck(col,mw,1,lambda _:None)
        calls=col.sched.get_or_create_filtered_deck.return_value.config.search_terms.add.call_args_list
        self.assertEqual([c.kwargs['order'] for c in calls],[1,6])
        self.assertTrue(all('-is:suspended -is:buried' in c.kwargs['search'] for c in calls))


class CommentAndTabTests(unittest.TestCase):
    def test_requested_organizer_must_add_note_and_keep_old(self):
        from nebli.qualidade_comentarios import organizador_adicional
        self.assertTrue(organizador_adicional({'Text':'old'},{'Text':'old'},[{'parent_nid':7}],7))
        self.assertFalse(organizador_adicional({'Text':'old'},{'Text':'overwritten'},[{'parent_nid':7}],7))
        self.assertFalse(organizador_adicional({'Text':'old'},{'Text':'old'},[],7))

    def test_date_resume_forces_old_tabs_and_keeps_fresh_valid_tabs(self):
        from nebli import explicacoes as e
        card=dict(cardId=1,note=2,ord=0,reps=0,deckName='NEBLI::A',
                  fields={'Text':{'value':'a {{c1::b}}','order':0}},question='a [...]',answer='a b')
        with tempfile.TemporaryDirectory() as tmp:
            db=e.open_store(Path(tmp)/'tabs.sqlite')
            version=e.style_version(e.STYLE.read_text())
            db.execute('insert into explicacoes values(?,?,?,?,?,?,?,?,?)',
                       (1,2,e.card_hash(['a {{c1::b}}'],0),'ok','text',None,version,'test','2026-11-10'))
            db.commit()
            call=lambda action,**kw:[dict(noteId=2,tags=[],fields=card['fields'])]
            with patch.object(e,'collect',return_value=[card]), patch.object(e,'liked_examples',return_value=[]), patch('nebli.contexto_tab.index',return_value={}):
                for stamp,expected in [('2026-11-10','1 cards a explicar'),('2026-11-12','0 cards a explicar')]:
                    db.execute('update explicacoes set gerado_em=?',(stamp,));db.commit()
                    output=io.StringIO()
                    with contextlib.redirect_stdout(output):e.generate(call,'deck:NEBLI*',db=db,simulate=True,redo_since='2026-11-12')
                    self.assertIn(expected,output.getvalue())
            db.close()


if __name__=='__main__':
    unittest.main()
