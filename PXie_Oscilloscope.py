import niscope
import nifgen
import numpy as np
import matplotlib.pyplot as plt
import time

# -------- CONFIGURE FUNCTION GENERATOR (PXIe-5413) --------
fgen_resource = "Func_Gen"   # change based on your slot number
scope_resource = "Oscilloscope"  # change based on your slot number

# Create function generator session
with nifgen.Session(fgen_resource) as fgen:
    # Configure output
    fgen.output_mode = nifgen.OutputMode.FUNC
    fgen.configure_standard_waveform(
        channel_name="0",
        waveform=nifgen.Waveform.SINE,
        amplitude=1.0,      # volts peak-to-peak
        frequency=1e6,      # 1 MHz
        dc_offset=0.0
    )
    fgen.initiate()  # start generating

    # -------- CONFIGURE OSCILLOSCOPE (PXIe-5114) --------
    with niscope.Session(scope_resource) as scope:
        scope.configure_vertical(channel_list="0", range=2.0, coupling=niscope.VerticalCoupling.DC)
        scope.configure_horizontal_timing(min_sample_rate=1e8, min_num_pts=1000)
        
        # Trigger on channel 0 (auto for now)
        scope.configure_trigger_immediate()

        # Initiate acquisition
        scope.initiate()

        # Wait a bit to let waveform stabilize
        time.sleep(0.5)

        # Fetch waveform
        waveform, wfm_info = scope.channels[0].fetch(num_samples=1000, timeout=5.0)

        # Stop generation
        fgen.abort()

        # -------- DISPLAY WAVEFORM --------
        times = np.linspace(0, wfm_info.actual_record_length / wfm_info.actual_sample_rate, wfm_info.actual_record_length)
        plt.plot(times, waveform)
        plt.title("Waveform Captured from PXIe-5114")
        plt.xlabel("Time (s)")
        plt.ylabel("Amplitude (V)")
        plt.grid(True)
        plt.show()
