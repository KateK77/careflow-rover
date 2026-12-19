from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='StoredFile', fields=[
        ('name', models.CharField(max_length=500, primary_key=True, serialize=False)),
        ('content', models.BinaryField()),
        ('created_at', models.DateTimeField(auto_now_add=True)),
    ])]
