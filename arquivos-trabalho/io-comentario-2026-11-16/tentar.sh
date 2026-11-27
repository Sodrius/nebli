cd /Users/davisousa/NEBLI
for esc in kenhub enhanced; do
  for i in $(seq 1 20); do
    python3 -u -m nebli.io_comentario aplicar arquivos-trabalho/io-comentario-2026-11-16/linhas.json --escopo $esc > arquivos-trabalho/io-comentario-2026-11-16/aplicar-$esc.log 2>&1 && break
    sleep 180
  done
done
echo FIM >> arquivos-trabalho/io-comentario-2026-11-16/aplicar-enhanced.log
