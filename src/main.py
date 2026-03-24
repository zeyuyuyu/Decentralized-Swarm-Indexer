import os
import logging
import asyncio
from typing import List, Dict
from .indexers import IndexerRegistry
from .models import IndexedData

logger = logging.getLogger(__name__)

class DecentralizedSwarmIndexer:
    def __init__(self, indexer_registry: IndexerRegistry):
        self.indexer_registry = indexer_registry

    async def index_data_sources(self) -> List[IndexedData]:
        indexed_data = []
        for indexer in self.indexer_registry.get_indexers():
            try:
                logger.info(f'Indexing data source: {indexer.name}')
                data = await indexer.index_data()
                indexed_data.extend(data)
            except Exception as e:
                logger.error(f'Error indexing data source {indexer.name}: {e}')
        return indexed_data

    async def run(self):
        while True:
            try:
                indexed_data = await self.index_data_sources()
                # Store or publish the indexed data as needed
                logger.info(f'Indexed {len(indexed_data)} data items')
            except Exception as e:
                logger.error(f'Error running indexer: {e}')
            await asyncio.sleep(60)  # Run every minute

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    indexer_registry = IndexerRegistry()
    indexer = DecentralizedSwarmIndexer(indexer_registry)
    asyncio.run(indexer.run())