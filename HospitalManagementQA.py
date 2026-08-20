from HospitalManagement import calculate_bill

P = F = 0

def test(n, name, inp, expected, actual):
    global P, F
    r = "PASS" if expected == actual else "FAIL"
    print(f"\n{'='*75}\nTEST CASE {n}\n{'='*75}")
    print("Test Name       :", name)
    print("Input           :", inp)
    print("Expected Result :", expected)
    print("Actual Result   :", actual)
    print("Test Result     :", r)
    P += r == "PASS"
    F += r == "FAIL"

def patient(age):
    return {"id": "P101", "name": "Rahul", "age": age}

def bill(age, dept, typ="Regular", labs=[], meds={}, ins=False, follow=False):
    return calculate_bill(patient(age), "Dr. Sharma", dept, typ, 30,
                          labs, meds, ins, follow)

print("="*75)
print("       HOSPITAL APPOINTMENT AND BILLING - QA TESTING")
print("="*75)

try:
    r=bill(35,"Cardiology"); test(1,"Regular Patient","Age=35, Cardiology","Valid","Valid")
except: test(1,"Regular Patient","Age=35, Cardiology","Valid","Error")

try:
    r=bill(35,"Cardiology","Emergency"); test(2,"Emergency Patient","Emergency","Valid","Valid")
except: test(2,"Emergency Patient","Emergency","Valid","Error")

try:
    r=bill(65,"General"); test(3,"Senior Citizen","Age=65","Valid","Valid")
except: test(3,"Senior Citizen","Age=65","Valid","Error")

try:
    r=bill(40,"Cardiology",ins=True); test(4,"Insurance Patient","Insurance=True","Insurance Applied","Insurance Applied" if r["insurance_coverage"]>0 else "Not Applied")
except: test(4,"Insurance Patient","Insurance=True","Insurance Applied","Error")

try:
    r=bill(40,"General","Follow-up",follow=True); test(5,"Follow-up Consultation","Follow-up=True",350,r["consultation_fee"])
except: test(5,"Follow-up Consultation","Follow-up=True",350,"Error")

try:
    r=bill(35,"General",labs=["blood"]); test(6,"Blood Lab Test","Lab=blood",300,r["lab_charges"])
except: test(6,"Blood Lab Test","Lab=blood",300,"Error")

try:
    r=bill(35,"General",labs=["blood","urine","xray"]); test(7,"Multiple Lab Tests","Blood+Urine+Xray",1000,r["lab_charges"])
except: test(7,"Multiple Lab Tests","3 lab tests",1000,"Error")

try:
    r=bill(35,"General",meds={"paracetamol":2}); test(8,"Medicine Charges","Paracetamol x2",100,r["medicine_charges"])
except: test(8,"Medicine Charges","Paracetamol x2",100,"Error")

try:
    r=bill(35,"General",meds={"paracetamol":2,"vitamin":1}); test(9,"Multiple Medicines","Paracetamol x2 + Vitamin",200,r["medicine_charges"])
except: test(9,"Multiple Medicines","2 medicines",200,"Error")

try:
    r=bill(40,"Cardiology","Emergency",ins=True); test(10,"Emergency With Insurance","Emergency + Insurance","Valid","Valid")
except: test(10,"Emergency With Insurance","Emergency + Insurance","Valid","Error")

try:
    r=bill(65,"General",ins=True); test(11,"Senior Citizen With Insurance","Age=65 + Insurance","Valid","Valid")
except: test(11,"Senior Citizen With Insurance","Age=65 + Insurance","Valid","Error")

try:
    r=bill(65,"General","Emergency"); test(12,"Emergency Senior Citizen","Age=65 + Emergency","Valid","Valid")
except: test(12,"Emergency Senior Citizen","Age=65 + Emergency","Valid","Error")

try:
    r=bill(40,"General","Follow-up",["blood"],{"vitamin":1},True,True)
    test(13,"Follow-up With Insurance","Follow-up + Lab + Medicine + Insurance","Valid","Valid")
except: test(13,"Follow-up With Insurance","Follow-up + Insurance","Valid","Error")

try:
    r=bill(40,"Neurology"); test(14,"Neurology Department","Department=Neurology",1200,r["consultation_fee"])
except: test(14,"Neurology Department","Neurology",1200,"Error")

try:
    r=bill(40,"Orthopedic"); test(15,"Orthopedic Department","Department=Orthopedic",800,r["consultation_fee"])
except: test(15,"Orthopedic Department","Orthopedic",800,"Error")

try:
    r=bill(10,"Pediatrics"); test(16,"Pediatrics Department","Department=Pediatrics",600,r["consultation_fee"])
except: test(16,"Pediatrics Department","Pediatrics",600,"Error")

try:
    bill(35,"Invalid"); test(17,"Invalid Department","Department=Invalid","Error","Accepted")
except ValueError: test(17,"Invalid Department","Department=Invalid","Error","Error")

try:
    calculate_bill(patient(35),"Dr. Sharma","General","Regular",0,[],{},False,False)
    test(18,"Invalid Consultation Duration","Duration=0","Error","Accepted")
except ValueError: test(18,"Invalid Consultation Duration","Duration=0","Error","Error")

try:
    bill(35,"General",labs=["InvalidTest"]); test(19,"Invalid Lab Test","Lab=InvalidTest","Error","Accepted")
except ValueError: test(19,"Invalid Lab Test","Lab=InvalidTest","Error","Error")

try:
    bill(35,"General",meds={"paracetamol":-1}); test(20,"Invalid Medicine Quantity","Quantity=-1","Error","Accepted")
except ValueError: test(20,"Invalid Medicine Quantity","Quantity=-1","Error","Error")

print("\n"+"="*75)
print("                    FINAL QA RESULT")
print("="*75)
print("Total Test Cases :", P+F)
print("Passed           :", P)
print("Failed           :", F)
print("Overall Result   :", "ALL TEST CASES PASSED" if F==0 else "SOME TEST CASES FAILED")
print("="*75)

if F: raise SystemExit(1)