from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey  # type: ignore[import-not-found]
from sqlalchemy.orm import declarative_base, sessionmaker, relationship  # type: ignore[import-not-found]

# Connect to local SQLite database
DATABASE_URL = "sqlite:///recruitment.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- TEACHERS TABLE ---
class Teacher(Base):
    __tablename__ = "teachers"

    teacher_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    location = Column(String(100), nullable=False)
    qualification = Column(String(100), nullable=False)
    experience = Column(Integer, default=0)
    subjects = Column(String(200), nullable=False)
    expected_salary = Column(Float, default=0.0)
    availability = Column(String(50), default="Full-time")  # Full-time / Part-time / Online

    applications = relationship("Application", back_populates="teacher")

# ---SCHOOLS TABLE ---
class School(Base):
    __tablename__ = "schools"

    school_id = Column(Integer, primary_key=True, index=True)
    school_name = Column(String(150), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    location = Column(String(100), nullable=False)
    contact_person = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)

    # One-to-Many relationship: One school can post many vacancies
    vacancies = relationship("Vacancy", back_populates="school")

# ---VACANCIES TABLE ---
class Vacancy(Base):
    __tablename__ = "vacancies"

    vacancy_id = Column(Integer, primary_key=True, index=True)
    school_id = Column(Integer, ForeignKey("schools.school_id"), nullable=False)
    subject = Column(String(100), nullable=False)
    qualification = Column(String(100), nullable=False)
    experience = Column(Integer, default=0)
    salary = Column(Float, default=0.0)
    job_type = Column(String(50), default="Full-time")  # Full-time / Part-time / Online
    status = Column(String(20), default="Open")          # Open / Closed
    description = Column(String(500), nullable=True)
    classes = Column(String(100), nullable=True)  # e.g., "Grade 1-5", "High School"

    # Links back to the School that posted this vacancy
    school = relationship("School", back_populates="vacancies")
    applications = relationship("Application", back_populates="vacancy")


class Application(Base):
    __tablename__ = "applications"

    application_id = Column(Integer, primary_key=True, index=True)
    teacher_id = Column(Integer, ForeignKey("teachers.teacher_id"), nullable=False)
    vacancy_id = Column(Integer, ForeignKey("vacancies.vacancy_id"), nullable=False)
    match_score = Column(Float, default=0.0)  # Score based on matching criteria
    assessment_score = Column(Float, default=0.0)  # Score from any assessments/tests
    status = Column(String(20), default="Pending")  # Pending / Accepted / Rejected

    # Relationships
    teacher = relationship("Teacher", back_populates="applications")
    vacancy = relationship("Vacancy", back_populates="applications")


    
# Create all tables in the database
def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("Teachers, Schools, Vacancies and Applications tables created successfully!")
