# Demonstração da aplicação

- [Repositório](https://github.com/karlitus222/essencia-rag-2026-2)
- [Vídeo MP4](https://github.com/karlitus222/essencia-rag-2026-2/releases/download/rag-demonstracao-2026-2/Demonstracao_Essencia_RAG.mp4)
- [Release com os arquivos](https://github.com/karlitus222/essencia-rag-2026-2/releases/tag/rag-demonstracao-2026-2)

Arquivo: `Demonstracao_Essencia_RAG.mp4`, 7min43s, 1920 × 1080, H.264/AAC, 14.786.617 bytes. A decodificação completa do vídeo e do áudio foi concluída sem erros. Dezesseis quadros distribuídos pelos capítulos foram extraídos para conferência.

O vídeo utiliza capturas reais da aplicação e do Qdrant em 30/11/2026. A edição aproxima regiões da tela, alterna capturas e exibe diagramas explicativos. Os intervalos entre ações e as esperas de processamento foram condensados; a duração de cada capítulo não representa o tempo de resposta. A narração é sintética, identificada na abertura e no rodapé; não utiliza nem imita uma gravação de voz do aluno.

## Sequência demonstrada

1. Finalidade da central de ajuda e leitura dos guias.
2. Divisão dos documentos, geração de embeddings e persistência no Qdrant.
3. Coleção real com 12 documentos, 13 pontos e vetores de 1.024 dimensões.
4. Pergunta por paráfrase sobre transportar um computador: recuperação da Mochila Urbana, similaridade 0,443.
5. Capacidade e preço da Garrafa Essencial: resposta com 500 ml, R$ 59,90 e fonte da ficha, similaridade 0,875.
6. Trechos reais do cliente Python: `/api/embed`, `/points/query`, montagem de contexto e `/api/chat`.
7. Atmosfera de Júpiter: similaridade máxima 0,226, nenhum trecho aprovado e geração não acionada.
8. Bateria do Fone Studio: ficha recuperada com similaridade 0,791, mas duração ausente; resposta sem quantidade de horas inventada.
9. Oito testes de integração aprovados e instruções de execução local.

As consultas usam o limite mínimo 0,42. As similaridades são medidas observadas nesta versão, não uma garantia de precisão geral. A aplicação e a demonstração utilizam conteúdo fictício e não consultam dados de clientes.

## Reproduzir

Com Python, Docker e os modelos preparados, execute `python executar.py` na raiz do projeto. A interface abre em `http://127.0.0.1:8508`. O Qdrant está em `http://127.0.0.1:6336/dashboard`.

Os comandos completos de instalação estão no README. Para repetir as verificações, execute `python -m unittest discover -s tests -v`.
