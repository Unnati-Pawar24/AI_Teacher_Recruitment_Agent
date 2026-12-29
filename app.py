import streamlit as st
from sqlalchemy.exc import IntegrityError    # type: ignore[import-not-found]
from database import SessionLocal, School, init_db

# Ensure database tables exist when the app starts
init_db()

st.set_page_config(page_title="Teacher Recruitment Portal")
st.title("School Registration")
st.write("Register your school to post teaching vacancies.")

# Create the registration form
with st.form("school_registration_form", clear_on_submit=True):
    school_name = st.text_input("School Name *")
    email = st.text_input("Official School Email *")
    location = st.text_input("Location (City / Area) *")
    contact_person = st.text_input("Contact Person / Organiser Name *")
    phone = st.text_input("Phone Number *")

    submitted = st.form_submit_button("Register School")

# Handle form submission
if submitted:
    # 1. Check that no required fields are empty
    if not all([school_name.strip(), email.strip(), location.strip(), contact_person.strip(), phone.strip()]):
        st.error("Please fill in all required fields.")
    else:
        db = SessionLocal()
        try:
            # 2. Create a new School object matching your database.py columns
            new_school = School(
                school_name=school_name.strip(),
                email=email.strip().lower(),
                location=location.strip(),
                contact_person=contact_person.strip(),
                phone=phone.strip()
            )
            # 3. Add and save (commit) to SQLite
            db.add(new_school)
            db.commit()
            db.refresh(new_school)

            st.success(f"**{new_school.school_name}** registered successfully! Your School ID is **{new_school.school_id}**.")
        
        except IntegrityError:
            db.rollback()
            st.error(" A school with this email is already registered.")
        except Exception as e:
            db.rollback()
            st.error(f" Something went wrong: {e}")
        finally:
            db.close()

# --- OPTIONAL: VIEW REGISTERED SCHOOLS BELOW THE FORM ---
st.divider()
st.subheader(" Registered Schools")

db = SessionLocal()
schools = db.query(School).all()
db.close()

if schools:
    school_data = [
        {
            "School ID": s.school_id,
            "School Name": s.school_name,
            "Email": s.email,
            "Location": s.location,
            "Contact Person": s.contact_person,
            "Phone": s.phone
        }
        for s in schools
    ]
    st.dataframe(school_data, use_container_width=True)
else:
    st.info("No schools registered yet. Fill out the form above to add one!")
