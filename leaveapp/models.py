from django.db import models

# Create your models here.
class Leave(models.Model):

    emp_name = models.CharField(max_length=100)
    leave_type = models.CharField(max_length=50)

    from_date = models.DateField()
    to_date = models.DateField()

    number_of_days = models.IntegerField()
    remaining_leaves = models.IntegerField()

    reason = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.emp_name} - {self.leave_type}"