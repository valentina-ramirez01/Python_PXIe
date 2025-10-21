
import time
import nifgen #API to control function generator PXIe-5413

with nifgen.Session("Func_Gen") as session: #opens session to NI function generator
    session.output_mode = nifgen.OutputMode.FUNC #FUNC will make generator ouput standard waveform

    # creates first waveform with the parameters below 
    session.configure_standard_waveform(
        waveform=nifgen.Waveform.SINE, 
        amplitude=5.0, 
        frequency=1000000, 
        dc_offset=0.0, 
        start_phase=0.0)
    
    #Starts timed session
    with session.initiate(): 
        time.sleep(5) #runs for x seconds

    # creates seconds waveform right after the first waveform with the parameters below 
    session.configure_standard_waveform(
        waveform=nifgen.Waveform.TRIANGLE, 
        amplitude=3.0, 
        frequency=1000000, 
        dc_offset=0.0, 
        start_phase=0.0)
    
    #Starts timed session
    with session.initiate(): 
        time.sleep(5) #runs for x seconds