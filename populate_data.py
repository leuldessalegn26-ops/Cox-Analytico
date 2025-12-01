import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cox_analytico.settings')
django.setup()

from landing.models import CompanyInfo, Service, Project, Testimonial, TeamMember
from django.core.files.base import ContentFile

def run():
    # Company Info
    if not CompanyInfo.objects.exists():
        CompanyInfo.objects.create(
            name="Cox Analytico",
            motto="Made to Measure",
            about_description="Cox Analytico is a premier AI integration and analytics firm based in Addis Ababa.",
            about_description_am="ኮክስ አናሊቲኮ በአዲስ አበባ የሚገኝ ቀዳሚ የኤአይ ውህደት እና ትንታኔ ድርጅት ነው።",
            mission="To empower businesses with data-driven insights.",
            mission_am="ንግዶችን በመረጃ በተደገፈ ግንዛቤ ማብቃት።",
            vision="To be the leading AI consultancy in Africa.",
            vision_am="በአፍሪካ መሪ የኤአይ አማካሪ መሆን።",
            phone="+251907731513",
            email="contact@coxanalytico.com",
            location="Addis Ababa, Ethiopia"
        )
        print("Created Company Info")

    # Services
    if not Service.objects.exists():
        Service.objects.create(
            title="AI Integration",
            title_am="ኤአይ ውህደት",
            description="Seamlessly integrate AI into your business workflows.",
            description_am="ኤአይን ወደ ንግድ ስራዎ በለስላሳ ሁኔታ ያስገቡ።",
            icon="fas fa-robot"
        )
        Service.objects.create(
            title="Data Analytics",
            title_am="መረጃ ትንታኔ",
            description="Turn data into actionable insights.",
            description_am="መረጃን ወደ ተግባራዊ ግንዛቤ ይለውጡ።",
            icon="fas fa-chart-line"
        )
        print("Created Services")

    # Projects
    if not Project.objects.exists():
        Project.objects.create(
            title="Retail Prediction Model",
            title_am="የችርቻሮ ትንበያ ሞዴል",
            description="Predicted sales trends for a major retailer.",
            description_am="ለአንድ ትልቅ ቸርቻሪ የሽያጭ አዝማሚያዎችን ተንብየናል።",
            # Image would need a file, skipping for now or using placeholder logic if needed
        )
        print("Created Projects")

    # Team
    if not TeamMember.objects.exists():
        TeamMember.objects.create(
            name="Abebe Kebede",
            role="Lead Data Scientist",
            role_am="ዋና የመረጃ ሳይንቲስት",
            bio="Expert in Machine Learning.",
            bio_am="በማሽን መማር ባለሙያ።"
        )
        print("Created Team")

if __name__ == '__main__':
    run()
