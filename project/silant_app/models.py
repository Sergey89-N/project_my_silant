
from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
    ROLE_CHOICES = [('CLIENT','Клиент'),('SERVICE','Сервисная организация'),('MANAGER','Менеджер')]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CLIENT')
    def __str__(self): return f"{self.user.username} ({self.get_role_display()})"
class Ref(models.Model):
    entity = models.CharField(max_length=100)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    def __str__(self): return f"{self.entity}: {self.name}"
class Machine(models.Model):
    serial_number = models.CharField('Зав. № машины', max_length=100, unique=True)
    model = models.CharField('Модель техники', max_length=200)
    engine_model = models.CharField('Модель двигателя', max_length=200)
    engine_serial = models.CharField('Зав. № двигателя', max_length=200, blank=True)
    transmission_model = models.CharField('Модель трансмиссии', max_length=200)
    transmission_serial = models.CharField('Зав. № трансмиссии', max_length=200, blank=True)
    drive_axle_model = models.CharField('Модель ведущего моста', max_length=200)
    drive_axle_serial = models.CharField('Зав. № ведущего моста', max_length=200, blank=True)
    steer_axle_model = models.CharField('Модель управляемого моста', max_length=200)
    steer_axle_serial = models.CharField('Зав. № управляемого моста', max_length=200, blank=True)
    contract = models.CharField('Договор поставки №, дата', max_length=200, blank=True)
    ship_date = models.DateField('Дата отгрузки с завода', null=True, blank=True)
    consignee = models.CharField('Грузополучатель (конечный потребитель)', max_length=255, blank=True)
    address = models.CharField('Адрес поставки (эксплуатации)', max_length=255, blank=True)
    options = models.TextField('Комплектация (доп. опции)', blank=True)
    client = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='client_machines', verbose_name='Клиент', blank=True)
    service_company = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='service_machines', verbose_name='Сервисная компания', blank=True)
    class Meta: ordering=['-ship_date']; verbose_name='Машина'; verbose_name_plural='Машины'
    def __str__(self): return f"{self.serial_number}"
class ServiceEvent(models.Model):
    kind = models.CharField('Вид ТО', max_length=200)
    date = models.DateField('Дата проведения ТО')
    hours = models.PositiveIntegerField('Наработка, м/час', default=0)
    order_no = models.CharField('№ заказ-наряда', max_length=200, blank=True)
    order_date = models.DateField('Дата заказ-наряда', null=True, blank=True)
    organization = models.CharField('Организация, проводившая ТО', max_length=200)
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='services', verbose_name='Машина')
    service_company = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='service_events', verbose_name='Сервисная компания')
    class Meta: ordering=['-date']; verbose_name='ТО'; verbose_name_plural='ТО'
    def __str__(self): return f"ТО {self.kind} для {self.machine} от {self.date}"
class Claim(models.Model):
    failure_date = models.DateField('Дата отказа')
    hours = models.PositiveIntegerField('Наработка, м/час', default=0)
    node = models.CharField('Узел отказа', max_length=200)
    description = models.TextField('Описание отказа', blank=True)
    recovery_method = models.CharField('Способ восстановления', max_length=200)
    parts_used = models.TextField('Используемые запасные части', blank=True)
    recovery_date = models.DateField('Дата восстановления', null=True, blank=True)
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='claims', verbose_name='Машина')
    service_company = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='claims', verbose_name='Сервисная компания')
    class Meta: ordering=['-failure_date']; verbose_name='Рекламация'; verbose_name_plural='Рекламации'
    @property
    def downtime(self):
        if self.recovery_date: return (self.recovery_date - self.failure_date).days
        return None
    def __str__(self): return f"Рекламация по {self.machine} от {self.failure_date}"
