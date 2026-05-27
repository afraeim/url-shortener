from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute
from settings import config

class BaseTable(Model):
    class Meta:
        host = "http://localhost:8000" 
class UrlMapping(BaseTable):
    class Meta:
        table_name = "urlMapping"

    s_url = UnicodeAttribute(hash_key=True)
    l_url = UnicodeAttribute()
    
