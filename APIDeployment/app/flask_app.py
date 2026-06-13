from app import create_app
from app.configs import ProductionConfig

app = create_app(ProductionConfig)