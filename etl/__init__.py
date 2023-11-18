from dagster import (
    AssetSelection,
    Definitions,
    define_asset_job,
    load_assets_from_modules,
)

import etl.player_pipeline as player_pipeline
import etl.enemy_pipeline as enemy_pipeline

player_assets = load_assets_from_modules([player_pipeline])
enemy_assets = load_assets_from_modules([enemy_pipeline])

# Addition: define a job that will materialize the assets
player_job = define_asset_job("player_etl", selection=AssetSelection.all())
enemy_job = define_asset_job("enemy_etl", selection=AssetSelection.all())

defs = Definitions(
    assets=all_assets,
    jobs=[player_job, enemy_job],
)
