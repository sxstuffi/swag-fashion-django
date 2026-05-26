import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'swag_fashion_site.settings')

import django

django.setup()

from django.contrib.auth.models import User
from django.utils import timezone

from fashion.models import Blog


admin, created = User.objects.get_or_create(username='admin')
if created:
    admin.set_password('admin12345')
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()

posts = [
    {
        'title': 'Что такое swag в современной моде',
        'short': 'Swag — это уверенность, streetwear и индивидуальность.',
        'full': '''Swag в современной моде — это не только одежда, но и способ самовыражения. В образе важны уверенность, свобода и умение сочетать простые вещи так, чтобы они выглядели цельно.

Основой такого стиля часто становятся oversize-футболки, худи, широкие джинсы, кроссовки, очки, цепи и минималистичные аксессуары. Главное правило — образ должен выглядеть естественно и подходить человеку.''',
    },
    {
        'title': 'База гардероба streetwear',
        'short': 'Худи, oversize-футболка, джинсы и кроссовки — основа образа.',
        'full': '''Базовый streetwear-гардероб можно собрать из нескольких универсальных вещей. В него входят свободная футболка, худи, прямые или широкие джинсы, удобные кроссовки, куртка и аксессуары.

Такие элементы легко комбинировать между собой. Благодаря этому можно создавать разные образы без большого количества одежды.''',
    },
    {
        'title': 'Аксессуары решают образ',
        'short': 'Цепи, очки, сумки и головные уборы делают стиль выразительным.',
        'full': '''Аксессуары помогают сделать образ завершённым. Даже простая одежда выглядит интереснее, если добавить очки, цепь, кольца, сумку или головной убор.

Важно не перегружать образ деталями. Лучше выбрать несколько акцентных элементов, которые подходят по цвету и настроению.''',
    },
]

for item in posts:
    Blog.objects.get_or_create(
        title=item['title'],
        defaults={
            'short_content': item['short'],
            'full_content': item['full'],
            'pub_date': timezone.now(),
            'author': admin,
        },
    )

print('Готово: тестовые статьи добавлены.')
print('Админ: admin')
print('Пароль: admin12345')
