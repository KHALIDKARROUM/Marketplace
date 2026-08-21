from django.core.validators import MinValueValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("item", "0002_alter_category_options_item")]

    operations = [
        migrations.AlterModelOptions(
            name="item",
            options={"ordering": ("-create_at",)},
        ),
        migrations.AlterField(
            model_name="item",
            name="price",
            field=models.DecimalField(decimal_places=2, max_digits=14, validators=[MinValueValidator(0)]),
        ),
    ]
