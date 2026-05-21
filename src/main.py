import asyncio
from viam.module.module import Module
from models.rf_detr import RfDetr as RfDetrModel


if __name__ == '__main__':
    asyncio.run(Module.run_from_registry())
