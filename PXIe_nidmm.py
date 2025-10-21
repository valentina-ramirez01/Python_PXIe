import nidmm
import time




with nidmm.Session("Dev1") as session:
    session.configureMeasurementDigits(nidmm.Function.DC_VOLTS, 10, 5.5)
    
    print("Measurement: " + str(session.read()))

