from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('MyApp', '0002_equipment_owner_phone')]

    operations = [
        migrations.AddField(
            model_name='equipment',
            name='photo',
            field=models.FileField(blank=True, help_text='Equipment photo', null=True, upload_to='equipment_photos/'),
        ),
    ]
