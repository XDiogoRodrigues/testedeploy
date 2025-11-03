from django.db import models

from stdimage import StdImageField

import uuid

def get_full_path(instance, file):
    ext = file.split('.')[-1]
    file = f'{instance.name}/{uuid.uuid4()}.{ext}'
    return file


class Product(models.Model):
    name = models.CharField('Nome', max_length=255)
    price = models.DecimalField('Preço', max_digits=8, decimal_places=2)
    image = StdImageField(upload_to=get_full_path, variations={'thumbnail':(150, 150, True)})
    quantity = models.IntegerField('Quantidade')

    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'Produtos'
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
