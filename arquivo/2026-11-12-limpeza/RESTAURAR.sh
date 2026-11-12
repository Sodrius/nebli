#!/bin/sh
# Desfaz a limpeza de 12/11/2026: devolve cada arquivo ao lugar original.
cd "$(dirname "$0")/../.."
mv 'arquivo/2026-11-12-limpeza/help-vazio' './--help'
