from dagster import (
    AssetSelection,
    Definitions,
    define_asset_job,
    load_assets_from_modules,
)

import etl.mongodb_ingestion_pipeline as mongo_pipelines

all_assets = load_assets_from_modules([mongo_pipelines])

# Addition: define a job that will materialize the assets
mongo_job = define_asset_job("mongo_job", selection=AssetSelection.all())

defs = Definitions(
    assets=all_assets,
    jobs=[mongo_job],
)
