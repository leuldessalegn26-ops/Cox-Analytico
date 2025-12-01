
from django.db import models

class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default="Cox Analytico")
    motto = models.CharField(max_length=300, default="Made to Measure")
    logo = models.ImageField(upload_to='company/', blank=True, null=True)
    about_description = models.TextField()
    about_description_am = models.TextField(blank=True, verbose_name="About Description (Amharic)")
    mission = models.TextField()
    mission_am = models.TextField(blank=True, verbose_name="Mission (Amharic)")
    vision = models.TextField()
    vision_am = models.TextField(blank=True, verbose_name="Vision (Amharic)")
    phone = models.CharField(max_length=20, default="+251907731513")
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=200, default="Addis Ababa, Ethiopia")
    facebook_link = models.URLField(blank=True)
    linkedin_link = models.URLField(blank=True)
    twitter_link = models.URLField(blank=True)
    instagram_link = models.URLField(blank=True)

    class Meta:
        verbose_name_plural = "Company Info"

    def __str__(self):
        return self.name

class Service(models.Model):
    title = models.CharField(max_length=200)
    title_am = models.CharField(max_length=200, blank=True, verbose_name="Title (Amharic)")
    description = models.TextField()
    description_am = models.TextField(blank=True, verbose_name="Description (Amharic)")
    icon = models.CharField(max_length=50, help_text="FontAwesome class (e.g., fa-solid fa-chart-line)")

    def __str__(self):
        return self.title

class Project(models.Model):
    title = models.CharField(max_length=200)
    title_am = models.CharField(max_length=200, blank=True, verbose_name="Title (Amharic)")
    description = models.TextField()
    description_am = models.TextField(blank=True, verbose_name="Description (Amharic)")
    image = models.ImageField(upload_to='projects/')
    case_study_link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    client_name = models.CharField(max_length=200)
    client_role = models.CharField(max_length=200, blank=True)
    feedback = models.TextField()
    feedback_am = models.TextField(blank=True, verbose_name="Feedback (Amharic)")
    client_image = models.ImageField(upload_to='testimonials/', blank=True, null=True)

    def __str__(self):
        return self.client_name

class TeamMember(models.Model):
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    role_am = models.CharField(max_length=200, blank=True, verbose_name="Role (Amharic)")
    bio = models.TextField(blank=True)
    bio_am = models.TextField(blank=True, verbose_name="Bio (Amharic)")
    image = models.ImageField(upload_to='team/')
    linkedin_link = models.URLField(blank=True)

    def __str__(self):
        return self.name

class ContactSubmission(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False, verbose_name="Read")

    class Meta:
        verbose_name_plural = "Contact Submissions"
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.name} - {self.submitted_at.strftime('%Y-%m-%d %H:%M')}"