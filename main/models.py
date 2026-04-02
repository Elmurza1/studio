from django.db import models
from django.utils.text import slugify


#Общее

class SiteSettings(models.Model):
    """

    """
    studio_name = models.CharField('Название студии', max_length=100)
    tagline = models.CharField('Слоган', max_length=255, blank=True)
    description = models.TextField('Описание студии', blank=True)
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Телефон', max_length=50, blank=True)
    address = models.CharField('Адрес', max_length=255, blank=True)
    whatsapp_url = models.URLField('Ссылка на WhatsApp', blank=True)
    instagram_url = models.URLField('Ссылка на Instagram', blank=True)
    founded_year = models.PositiveSmallIntegerField('Год основания', null=True, blank=True)

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.studio_name


class Statistic(models.Model):
    label = models.CharField('Подпись', max_length=100)
    value = models.PositiveIntegerField('Значение')
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Счётчик'
        verbose_name_plural = 'Счётчики'
        ordering = ['order']

    def __str__(self):
        return f'{self.label}: {self.value}'


class TimelineEvent(models.Model):
    year = models.PositiveSmallIntegerField('Год')
    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Описание', blank=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Событие хронологии'
        verbose_name_plural = 'Хронология'
        ordering = ['order', 'year']

    def __str__(self):
        return f'{self.year} — {self.title}'


class FAQ(models.Model):
    """

    """
    question = models.CharField('Вопрос', max_length=500)
    answer = models.TextField('Ответ')
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Отображать', default=True)

    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'FAQ'
        ordering = ['order']

    def __str__(self):
        return self.question


#Команда

class TeamMember(models.Model):
    name = models.CharField('Имя', max_length=100)
    role = models.CharField('Должность', max_length=100)
    bio = models.TextField('Биография', blank=True)
    photo = models.ImageField('Фото', upload_to='team/')
    instagram = models.URLField('Instagram', blank=True)
    linkedin = models.URLField('LinkedIn', blank=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активен', default=True)

    class Meta:
        verbose_name = 'Член команды'
        verbose_name_plural = 'Команда'
        ordering = ['order']

    def __str__(self):
        return self.name


class Vacancy(models.Model):
    title = models.CharField('Должность', max_length=200)
    slug = models.SlugField('URL', unique=True, blank=True)
    department = models.CharField('Отдел', max_length=100, blank=True)
    description = models.TextField('Описание вакансии')
    requirements = models.TextField('Требования', blank=True)
    conditions = models.TextField('Условия работы', blank=True)
    is_active = models.BooleanField('Активна', default=True)
    created_at = models.DateTimeField('Дата публикации', auto_now_add=True)

    class Meta:
        verbose_name = 'Вакансия'
        verbose_name_plural = 'Вакансии'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


#Услуги

class Service(models.Model):
    title = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL', unique=True, blank=True)
    icon = models.CharField('Иконка Phosphor', max_length=100, blank=True)
    short_desc = models.TextField('Краткое описание')
    full_desc = models.TextField('Полное описание', blank=True)
    hero_text = models.CharField('Подзаголовок на странице', max_length=300, blank=True)
    is_active = models.BooleanField('Активна', default=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    meta_title = models.CharField('SEO заголовок', max_length=200, blank=True)
    meta_description = models.TextField('SEO описание', blank=True)

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['order']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ServiceProcess(models.Model):
    service = models.ForeignKey(
        Service, on_delete=models.CASCADE,
        related_name='process_steps', verbose_name='Услуга'
    )
    step_number = models.PositiveSmallIntegerField('Номер шага')
    title = models.CharField('Заголовок шага', max_length=200)
    description = models.TextField('Описание шага')
    icon = models.CharField('Иконка', max_length=100, blank=True)

    class Meta:
        verbose_name = 'Шаг процесса'
        verbose_name_plural = 'Шаги процесса'
        ordering = ['step_number']

    def __str__(self):
        return f'{self.service} — Шаг {self.step_number}: {self.title}'


#Портфолио

class CaseCategory(models.Model):
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField('URL', unique=True, blank=True)

    class Meta:
        verbose_name = 'Категория кейса'
        verbose_name_plural = 'Категории кейсов'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Case(models.Model):
    title = models.CharField('Название проекта', max_length=200)
    slug = models.SlugField('URL', unique=True, blank=True)
    category = models.ForeignKey(
        CaseCategory, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='cases', verbose_name='Категория'
    )
    client = models.CharField('Клиент', max_length=200, blank=True)
    tech_stack = models.CharField('Стек технологий', max_length=500, blank=True)
    release_year = models.PositiveSmallIntegerField('Год релиза', null=True, blank=True)
    cover_image = models.ImageField('Обложка', upload_to='cases/')
    short_desc = models.TextField('Краткое описание')
    challenge = models.TextField('Бизнес-задача', blank=True)
    solution = models.TextField('Наше решение', blank=True)
    result = models.TextField('Результат', blank=True)
    is_featured = models.BooleanField('Показывать на главной', default=False)
    is_active = models.BooleanField('Активен', default=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    next_case = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='+', verbose_name='Следующий кейс'
    )
    meta_title = models.CharField('SEO заголовок', max_length=200, blank=True)
    meta_description = models.TextField('SEO описание', blank=True)

    class Meta:
        verbose_name = 'Кейс'
        verbose_name_plural = 'Кейсы'
        ordering = ['order']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class CaseImage(models.Model):
    case = models.ForeignKey(
        Case, on_delete=models.CASCADE,
        related_name='images', verbose_name='Кейс'
    )
    image = models.ImageField('Изображение', upload_to='cases/gallery/')
    caption = models.CharField('Подпись', max_length=300, blank=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Изображение кейса'
        verbose_name_plural = 'Изображения кейса'
        ordering = ['order']

    def __str__(self):
        return f'{self.case} — изображение {self.order}'


#Блог

class BlogCategory(models.Model):
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField('URL', unique=True, blank=True)
    color = models.CharField('Цвет тега (HEX)', max_length=7, default='#000000')

    class Meta:
        verbose_name = 'Категория блога'
        verbose_name_plural = 'Категории блога'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    title = models.CharField('Заголовок', max_length=300)
    slug = models.SlugField('URL', unique=True, blank=True)
    category = models.ForeignKey(
        BlogCategory, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='posts', verbose_name='Категория'
    )
    cover_image = models.ImageField('Обложка', upload_to='blog/')
    excerpt = models.TextField('Краткое описание (превью)')
    content = models.TextField('Полный текст статьи (HTML)')
    read_time = models.PositiveSmallIntegerField('Время чтения (мин)', null=True, blank=True)
    author = models.ForeignKey(
        TeamMember, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='posts', verbose_name='Автор'
    )
    is_published = models.BooleanField('Опубликована', default=False)
    published_at = models.DateTimeField('Дата публикации', null=True, blank=True)
    meta_title = models.CharField('SEO заголовок', max_length=200, blank=True)
    meta_description = models.TextField('SEO описание', blank=True)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Блог'
        ordering = ['-published_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


#Заявки

class ContactRequest(models.Model):
    name = models.CharField('Имя клиента', max_length=200)
    phone = models.CharField('Телефон', max_length=50, blank=True)
    email = models.EmailField('Email', blank=True)
    service = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='contact_requests', verbose_name='Выбранная услуга'
    )
    message = models.TextField('Сообщение', blank=True)
    created_at = models.DateTimeField('Дата заявки', auto_now_add=True)
    is_processed = models.BooleanField('Обработана', default=False)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} — {self.created_at:%d.%m.%Y}'
