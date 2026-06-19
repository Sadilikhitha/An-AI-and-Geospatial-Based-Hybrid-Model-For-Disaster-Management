from urllib import request

from django.db.models import Count
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import VotingClassifier
# Create your views here.
from Remote_User.models import ClientRegister_Model,detect_geospatial_analysis_for_disaster,detection_ratio,detection_accuracy
from django.contrib import messages

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            enter = ClientRegister_Model.objects.get(username=username, password=password)
            request.session["userid"] = enter.id
            return redirect('ViewYourProfile')
        
        except ClientRegister_Model.DoesNotExist:
            # ✅ THIS IS THE KEY CHANGE
            messages.error(request, "Invalid Username or Password")

    return render(request, 'RUser/login.html')


def index(request):
    return render(request, 'RUser/index.html')

def Add_DataSet_Details(request):

    return render(request, 'RUser/Add_DataSet_Details.html', {"excel_data": ''})


def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phoneno = request.POST.get('phoneno')
        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')
        address = request.POST.get('address')
        gender = request.POST.get('gender')
        ClientRegister_Model.objects.create(username=username, email=email, password=password, phoneno=phoneno,
                                            country=country, state=state, city=city,address=address,gender=gender)

        obj = "Registered Successfully"
        return render(request, 'RUser/Register1.html',{'object':obj})
    else:
        return render(request,'RUser/Register1.html')

def ViewYourProfile(request):
    userid = request.session['userid']
    obj = ClientRegister_Model.objects.get(id= userid)
    return render(request,'RUser/ViewYourProfile.html',{'object':obj})


def Detection_Of_Geospatial_Analysis_for_Disaster(request):
    if request.method == "POST":

        Fid = request.POST.get('Fid')
        EDate = request.POST.get('EDate')
        ETime = request.POST.get('ETime')
        Latitude = request.POST.get('Latitude')
        Longitude = request.POST.get('Longitude')
        Type = request.POST.get('Type')
        Depth = request.POST.get('Depth')
        Depth_Error = request.POST.get('Depth_Error')
        Depth_Seismic_Stations = request.POST.get('Depth_Seismic_Stations')
        Magnitude = request.POST.get('Magnitude')
        Magnitude_Type = request.POST.get('Magnitude_Type')
        Azimuthal_Gap = request.POST.get('Azimuthal_Gap')
        Root_Mean_Square = request.POST.get('Root_Mean_Square')
        EID = request.POST.get('EID')
        Source = request.POST.get('Source')
        Location_Source = request.POST.get('Location_Source')
        Magnitude_Source = request.POST.get('Magnitude_Source')

        # 🔥 1. EMPTY VALIDATION
        if not (Fid and Latitude and Longitude and Magnitude and Depth):
            return render(request,
                'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html',
                {'error': '⚠️ Please enter all required details'}
            )

        # 🔥 2. TYPE + RANGE VALIDATION
        try:
            Latitude = float(Latitude)
            Longitude = float(Longitude)
            Magnitude = float(Magnitude)
            Depth = float(Depth)
            Depth_Error = float(Depth_Error)
            Depth_Seismic_Stations = int(Depth_Seismic_Stations)
            Azimuthal_Gap = float(Azimuthal_Gap)
            Root_Mean_Square = float(Root_Mean_Square)
        except:
            return render(request,
                'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html',
                {'error': '⚠️ Enter correct numeric values'}
            )

        # 🔥 3. RANGE CHECK
        if Latitude < -90 or Latitude > 90:
            return render(request,
                'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html',
                {'error': '⚠️ Latitude must be between -90 and 90'}
            )

        if Longitude < -180 or Longitude > 180:
            return render(request,
                'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html',
                {'error': '⚠️ Longitude must be between -180 and 180'}
            )

        # ================== YOUR ML CODE (UNCHANGED) ==================
        import pandas as pd
        df = pd.read_csv('Datasets.csv')

        def apply_response(Label):
            return 0 if Label == 0 else 1

        df['results'] = df['Label'].apply(apply_response)

        from sklearn.feature_extraction.text import CountVectorizer
        cv = CountVectorizer()
        X = df['Fid'].apply(str)
        y = df['results']
        X = cv.fit_transform(X)

        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20)

        from sklearn.ensemble import VotingClassifier
        from sklearn.neural_network import MLPClassifier
        from sklearn.naive_bayes import MultinomialNB
        from sklearn import svm
        from sklearn.linear_model import LogisticRegression
        from sklearn.ensemble import GradientBoostingClassifier

        models = []
        models.append(('mlpc', MLPClassifier().fit(X_train, y_train)))
        models.append(('nb', MultinomialNB().fit(X_train, y_train)))
        models.append(('svm', svm.LinearSVC().fit(X_train, y_train)))
        models.append(('lr', LogisticRegression().fit(X_train, y_train)))
        models.append(('gb', GradientBoostingClassifier().fit(X_train, y_train)))

        classifier = VotingClassifier(models)
        classifier.fit(X_train, y_train)

        vector1 = cv.transform([Fid]).toarray()
        prediction = classifier.predict(vector1)[0]

        val = 'Low' if prediction == 0 else 'High'

        # ================== SAVE ==================
        detect_geospatial_analysis_for_disaster.objects.create(
            Fid=Fid,
            EDate=EDate,
            ETime=ETime,
            Latitude=Latitude,
            Longitude=Longitude,
            Type=Type,
            Depth=Depth,
            Depth_Error=Depth_Error,
            Depth_Seismic_Stations=Depth_Seismic_Stations,
            Magnitude=Magnitude,
            Magnitude_Type=Magnitude_Type,
            Azimuthal_Gap=Azimuthal_Gap,
            Root_Mean_Square=Root_Mean_Square,
            EID=EID,
            Source=Source,
            Location_Source=Location_Source,
            Magnitude_Source=Magnitude_Source,
            Prediction=val
        )

        return render(request,
            'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html',
            {'objs': val}
        )

    return render(request, 'RUser/Detection_Of_Geospatial_Analysis_for_Disaster.html')



