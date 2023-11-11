install:
	pip install .

create-bans-table:
	python3 database/models/bans_model.py

create-match-summary-table:
	python3 database/models/match_summary_model.py

create-teams-summary-table:
	python3 database/models/teams_summary_model.py

create-participants-ids-table:
	python3 database/models/participants_match_ids_model.py

create-participants-summary-table:
	python3 database/models/participants_match_summary_model.py

insert-bans-table:
	python3 etl/bans_pipeline.py

insert-match-summary-table:
	python3 etl/match_summary_pipeline.py

insert-teams-summary-table:
	python3 etl/teams_summary_pipeline.py

insert-participants-ids-table:
	python3 etl/participants_match_ids_pipeline.py

insert-participants-summary-table:
	python3 etl/participants_match_summary_pipeline.py