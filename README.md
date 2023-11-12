## Project Legends ETL


### Sampling Cutouts

Initial Timestamp: 2023/07/18 (1689638401)

First Batch: Initial Timestamp - 2023/11/12


### References
Riot Watcher Docs: https://riot-watcher.readthedocs.io/en/latest/riotwatcher/LeagueOfLegends/index.html


### Transformação de Dados
Criar cinco tabelas:

- Tabela Match Summary excluindo as chaves "participants" e "teams"
- Tabela Teams
- Tabela Bans
- Tabela Participants Ids
- Tabela Participants Summary

Todas terão PRIMARY_KEY = matchId

### Possíveis Objetivos
- Top N (e combinações de) campeões que te ajudam a vencer no time.
- Top N (e combinações de) campeões que mais vencem contra você.
- Personagem mais banido pelo jogador.
- Top N personagens mais banidos do Time.
- Top N personagens mais banidos do Time Inimigo.
- Pegar ideias do relatório anual de contas da Riot.


### Initiate MongoDB Container
docker run -d --name mongo-legends -e MONGO_INITDB_ROOT_USERNAME=mongoadmin -e MONGO_INITDB_ROOT_PASSWORD=mongoadmin -p 27017:27017 -v mongo-legends:/data/db  mongo:7.0

### Initiate Postgres Container
docker run -d \
  --name meu_postgres_container \
  -e POSTGRES_USER=postgresadmin \
  -e POSTGRES_PASSWORD=postgresadmin \
  -e POSTGRES_DB=postgres_legends \
  -p 5432:5432 \
  -v postgres_legends:/var/lib/postgresql/data \
  postgres:16.0

### Execute MongoDB Container
docker exec -it mongo-legends mongosh