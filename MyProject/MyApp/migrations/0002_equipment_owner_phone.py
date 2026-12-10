from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('MyApp', '0001_initial')]

    operations = [
        migrations.AddField(
            model_name='equipment',
            name='owner_phone',
            field=models.CharField(blank=True, help_text='Owner contact number', max_length=20),
        ),
    ]
