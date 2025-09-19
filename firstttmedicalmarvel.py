import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# Set page configuration
st.set_page_config(page_title="Health Assistant",
                   layout="wide",
                   page_icon="🧑‍⚕️")



# Main title and subheader
st.title("Medical Marvels") 
st.subheader("Hii, Welcome to Medical Marvels :wave:")

st.write("Welcome to our AI-powered disease prediction app,\
          where cutting-edge technology meets healthcare accessibility. Our app\
         is revolutionizing the way individuals monitor and manage their health by harnessing \
         the power of artificial intelligence. Using advanced algorithms and machine learning techniques,\
          we provide personalized predictions for a range of diseases and health conditions.\
          \
          \n  \
          At our core,\
          we believe that proactive healthcare should be accessible to everyone. With our user-friendly\
         interface and intuitive design, individuals can easily input their health data and receive accurate\
           predictions tailored to their unique health profile.\
        Whether it's identifying potential risks or guiding preventive measures,\
        our app empowers users to take control of their health journey.\
        Backed by a team of experts in both medicine and AI, we are committed to delivering reliable \
       and trustworthy predictions that prioritize user privacy and data security. \
         Our mission is to leverage technology for the betterment of global health, one prediction at a time.\
         \n\
             \
         Join us on this journey towards a healthier future, where knowledge is power and prevention is key.\
        Welcome to the forefront of AI-driven healthcare innovation. Welcome to Medical Marvels")




# Custom CSS styles
st.markdown("""
 <style>
    body {
        font-family: Arial, sans-serif;
        background-image: url('https://www.freepik.com/free-vector/technology-background_4189694.htm#query=link%20background&position=0&from_view=keyword&track=ais&uuid=ee5c4b09-a440-4d09-a8d7-2a08c069d51c');
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    .highlight {
        color: #007bff !important;
    }
    .subheader-text {
        color: #28a745;
    }
    .section-header {
        font-size: 24px;
        margin-bottom: 20px;
        color: #333;
    }
    .creator-details {
        font-size: 18px;
        margin-bottom: 10px;
        color: #555;
    }
    .content-container {
        background-color: rgba(255, 255, 255, 0.8);
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }
    .about-us-container {
        background-color: rgba(255, 255, 255, 0.8);
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }
    .content-title {
        font-size: 32px;
        margin-bottom: 20px;
        color: #333;
    }
    .content-text {
        font-size: 16px;
        color: #666;
    }
    .sidebar {
        background-color: rgba(255, 255, 255, 0.8);
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

# About Us section
st.markdown("""
    <div class="highlight">
        <h2>About the creators</h2>
        <p>We're passionate about combining cutting-edge technology with healthcare \
            to create innovative solutions that empower individuals to take control of their health.</p>
    </div>
    """, unsafe_allow_html=True
)

# Create two columns for the creators
col1, col2 = st.columns(2)

# Creator 1 details
with col1:
    # Creator details
    with st.container(): 
        st.markdown("<h3 class='creator-details'>Aishwarya Lomesh</h3>", unsafe_allow_html=True) 
        st.markdown("<p class='creator-details'>Email: samayarasharma778@gmail.com</p>", unsafe_allow_html=True) 
        st.markdown("<p class='creator-details'>Phone: +91 9301361100</p>", unsafe_allow_html=True)
#st.image("john_doe_photo.jpg", caption="Aishwarya", width=200)


# Sidebar navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['About Us', 'Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction', 'Feedback'],
                           menu_icon='hospital-fill',
                           icons=['bookmark-dash-fill','activity', 'heart', 'person','chat-square-text-fill'],
                           default_index=0)

# Load saved models
working_dir = os.path.dirname(os.path.abspath(__file__))
diabetes_model = pickle.load(open(f'{working_dir}/saved_models/diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open(f'{working_dir}/saved_models/heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open(f'{working_dir}/saved_models/parkinsons_model.sav', 'rb'))




# Disease prediction pages
if selected == 'Diabetes Prediction':
    # Diabetes prediction page code here
    # page title
    st.title('Diabetes Prediction using ML')

    # getting the input data from the user
    col1, col2, col3 = st.columns(3)

    with col1:
        Pregnancies = st.text_input('Number of Pregnancies')

    with col2:
        Glucose = st.text_input('Glucose Level')

    with col3:
        BloodPressure = st.text_input('Blood Pressure value')

    with col1:
        SkinThickness = st.text_input('Skin Thickness value')

    with col2:
        Insulin = st.text_input('Insulin Level')

    with col3:
        BMI = st.text_input('BMI value')

    with col1:
        DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')

    with col2:
        Age = st.text_input('Age of the Person')


    # code for Prediction
    diab_diagnosis = ''

    # creating a button for Prediction

    if st.button('Diabetes Test Result'):

        user_input = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin,
                      BMI, DiabetesPedigreeFunction, Age]

        user_input = [float(x) for x in user_input]

        diab_prediction = diabetes_model.predict([user_input])

        if diab_prediction[0] == 1:
            diab_diagnosis = 'The person is diabetic'
        else:
            diab_diagnosis = 'The person is not diabetic'

    st.success(diab_diagnosis)


if selected == 'Heart Disease Prediction':
    # Heart disease prediction page code here
    # page title
    st.title('Heart Disease Prediction using ML')

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.text_input('Age')

    with col2:
        sex = st.text_input('Sex')

    with col3:
        cp = st.text_input('Chest Pain types')

    with col1:
        trestbps = st.text_input('Resting Blood Pressure')

    with col2:
        chol = st.text_input('Serum Cholestoral in mg/dl')

    with col3:
        fbs = st.text_input('Fasting Blood Sugar > 120 mg/dl')

    with col1:
        restecg = st.text_input('Resting Electrocardiographic results')

    with col2:
        thalach = st.text_input('Maximum Heart Rate achieved')

    with col3:
        exang = st.text_input('Exercise Induced Angina')

    with col1:
        oldpeak = st.text_input('ST depression induced by exercise')

    with col2:
        slope = st.text_input('Slope of the peak exercise ST segment')

    with col3:
        ca = st.text_input('Major vessels colored by flourosopy')

    with col1:
        thal = st.text_input('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect')

    # code for Prediction
    heart_diagnosis = ''

    # creating a button for Prediction

    if st.button('Heart Disease Test Result'):

        user_input = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]

        user_input = [float(x) for x in user_input]

        heart_prediction = heart_disease_model.predict([user_input])

        if heart_prediction[0] == 1:
            heart_diagnosis = 'The person is having heart disease'
        else:
            heart_diagnosis = 'The person does not have any heart disease'

    st.success(heart_diagnosis)


if selected == "Parkinsons Prediction":
    
    # Parkinson's disease prediction page code here
    # page title
   st.title("Parkinson's Disease Prediction using ML")

   col1, col2, col3, col4, col5 = st.columns(5)

   with col1:
       fo = st.text_input('MDVP:Fo(Hz)')

   with col2:
       fhi = st.text_input('MDVP:Fhi(Hz)')

   with col3:
       flo = st.text_input('MDVP:Flo(Hz)')

   with col4:
       Jitter_percent = st.text_input('MDVP:Jitter(%)')

   with col5:
       Jitter_Abs = st.text_input('MDVP:Jitter(Abs)')

   with col1:
       RAP = st.text_input('MDVP:RAP')

   with col2:
       PPQ = st.text_input('MDVP:PPQ')

   with col3:
       DDP = st.text_input('Jitter:DDP')

   with col4:
       Shimmer = st.text_input('MDVP:Shimmer')

   with col5:
       Shimmer_dB = st.text_input('MDVP:Shimmer(dB)')

   with col1:
       APQ3 = st.text_input('Shimmer:APQ3')

   with col2:
       APQ5 = st.text_input('Shimmer:APQ5')

   with col3:
       APQ = st.text_input('MDVP:APQ')

   with col4:
       DDA = st.text_input('Shimmer:DDA')

   with col5:
       NHR = st.text_input('NHR')

   with col1:
       HNR = st.text_input('HNR')

   with col2:
       RPDE = st.text_input('RPDE')

   with col3:
       DFA = st.text_input('DFA')

   with col4:
       spread1 = st.text_input('spread1')

   with col5:
       spread2 = st.text_input('spread2')

   with col1:
       D2 = st.text_input('D2')

   with col2:
       PPE = st.text_input('PPE')

   # code for Prediction
   parkinsons_diagnosis = ''

   # creating a button for Prediction    
   if st.button("Parkinson's Test Result"):

       user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs,
                     RAP, PPQ, DDP,Shimmer, Shimmer_dB, APQ3, APQ5,
                     APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]

       user_input = [float(x) for x in user_input]

       parkinsons_prediction = parkinsons_model.predict([user_input])

       if parkinsons_prediction[0] == 1:
           parkinsons_diagnosis = "The person has Parkinson's disease"
       else:
           parkinsons_diagnosis = "The person does not have Parkinson's disease"

   st.success(parkinsons_diagnosis)
   st.write("""
### Understanding Parkinson's Disease

Parkinson's disease is a progressive neurological disorder that affects movement. It develops gradually, often starting with minor tremors or stiffness in the limbs, and worsens over time. While the exact cause of Parkinson's disease is unknown, it is believed to involve a combination of genetic and environmental factors.

#### Symptoms

The primary symptoms of Parkinson's disease include:

- **Tremors:** Involuntary shaking, usually in the hands, arms, legs, jaw, or face.
- **Bradykinesia:** Slowed movement and difficulty initiating movement.
- **Muscle rigidity:** Stiffness and resistance to movement in the muscles.
- **Postural instability:** Impaired balance and coordination, leading to difficulty in walking and maintaining posture.

In addition to these core symptoms, Parkinson's disease can also cause a range of secondary symptoms, including:

- Changes in speech and writing
- Impaired sense of smell
- Sleep disturbances
- Cognitive impairment
- Depression and anxiety

#### Diagnosis and Treatment

Diagnosing Parkinson's disease can be challenging, as there are no specific tests to confirm it. Instead, doctors rely on a combination of medical history, physical examination, and neurological tests to make a diagnosis.

While there is currently no cure for Parkinson's disease, treatment aims to manage symptoms and improve quality of life. This typically involves a combination of medication, physical therapy, and lifestyle modifications. In some cases, surgery may be recommended to alleviate symptoms.

#### Living with Parkinson's

Living with Parkinson's disease can be challenging, but with proper management and support, many individuals are able to maintain an active and fulfilling life. Support groups, education programs, and access to specialized care can all help individuals and their families cope with the challenges of Parkinson's disease.

#### Research and Hope

Research into Parkinson's disease is ongoing, with scientists working to better understand the underlying causes and develop more effective treatments. Advances in genetics, brain imaging, and other fields hold promise for improved therapies and, ultimately, a cure for Parkinson's disease.

### Get Involved

Whether you're living with Parkinson's disease, caring for someone who is, or simply interested in supporting the cause, there are many ways to get involved. From fundraising events to advocacy efforts, every contribution helps raise awareness and support research towards finding a cure.
""")

   



if selected == "Feedback":
    # Feedback page code here
    #feedback test box
  if "my_input" not in st.session_state:
    st.session_state["my_input"] = ""
    
  my_input = st.text_input("We value your input! Your feedback is crucial in helping us improve our app and provide\
                           you with the best experience possible.\
                           Please feel free to share your thoughts, suggestions, and any issues you encounter.\
                           Together, we can make our app even better ",st.session_state["my_input"])
  submit = st.button("Submit")
  if submit:
      st.session_state["my_input"] = my_input
      st.write("You have entered:", my_input)
   

    
