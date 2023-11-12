all: install create-table

install:
	pip install .

create-tables :
	python3 database/models/bans_model.py && \
	python3 database/models/teams_summary_model.py && \
	python3 database/models/match_summary_model.py && \
	python3 database/models/participants_match_ids_model.py && \
	python3 database/models/participants_match_summary_model.py && \
	python3 database/models/champions_model.py

dagster-assets:
	dagster dev -f etl/pipeline.py

dagster-jobs:
	dagster dev -f etl/__init__.py

