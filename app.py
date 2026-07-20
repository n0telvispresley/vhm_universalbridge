import streamlit as st
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="VHM Universal Bridge", layout="wide")

# --- THEME-AWARE CUSTOM CSS ---
st.markdown("""
    <style>
    /* Streamlit Native Variables: Automatically switches between Dark/Light mode */
    .stButton > button { color: var(--text-color) !important; font-weight: bold; border-color: var(--text-color) !important; }
    .stTabs [data-baseweb="tab-list"] button { color: var(--text-color) !important; }
    h1, h2, h3, h4 { color: var(--text-color) !important; }
    
    .credit-box { 
        padding: 10px; 
        background-color: var(--secondary-background-color); 
        color: var(--text-color); 
        border: 1px solid var(--text-color);
        border-radius: 5px; 
        text-align: center; 
        font-weight: bold; 
        margin-bottom: 20px;
    }
    .demo-commands { 
        background-color: transparent; 
        border: 1px dashed var(--text-color); 
        padding: 15px; 
        border-radius: 5px; 
        margin-top: 20px;
        color: var(--text-color);
    }
    </style>
""", unsafe_allow_html=True)


# --- LOGIN SYSTEM ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    # Centered Login UI
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.title("VHM Universal Bridge 🌉")
        st.markdown("### Copilot Workspace Login")
        st.divider()
        
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Access Workspace")
            
            if submit:
                if username == "tester" and password == "vhm2026":
                    st.session_state.logged_in = True
                    # Grant fresh credits on every successful login
                    st.session_state.credits = 500 
                    st.rerun()
                else:
                    st.error("Invalid credentials.")
        
        # Display test credentials clearly for testers
        st.info("**MVP Test Credentials:**\n* **Username:** `tester`\n* **Password:** `vhm2026`")
        
    st.stop() # Halts the script here so the main app doesn't render behind the login screen


# --- MOCK DATABASE SCENARIOS ---
SCENARIOS = {
    "latch": {
        "title": "Single-Stage Latching Logic",
        "variables": "Start_PB, Stop_PB, Motor_Coil",
        "st_code": "PROGRAM MotorStarter\nVAR\n    Start_PB   : BOOL;\n    Stop_PB    : BOOL;\n    Motor_Coil : BOOL;\nEND_VAR\n\nIF Stop_PB = FALSE THEN\n    Motor_Coil := FALSE;\nELSIF Start_PB = TRUE THEN\n    Motor_Coil := TRUE;\nEND_IF;\nEND_PROGRAM",
        "ascii_art": "|   Start_PB                                           Motor_Coil    |\n|-----[ ]-------+-----------------------------------------( )--------|\n|               |                                                    |\n|  Motor_Coil   |                                                    |\n|-----[ ]-------+                                                    |\n|                                                                    |\n|   Stop_PB                                                          |\n|-----[\]------------------------------------------------------------|"
    },
    "tank": {
        "title": "Water Tank Level Control",
        "variables": "Low_Level_Sensor, High_Level_Sensor, Fill_Valve",
        "st_code": "PROGRAM TankController\nVAR\n    Low_Level_Sensor  : BOOL;\n    High_Level_Sensor : BOOL;\n    Fill_Valve        : BOOL;\nEND_VAR\n\nIF Low_Level_Sensor THEN\n    Fill_Valve := TRUE;\nELSIF High_Level_Sensor THEN\n    Fill_Valve := FALSE;\nEND_IF;\nEND_PROGRAM",
        "ascii_art": "|  Low_Sensor          High_Sensor                     Fill_Valve    |\n|-----[ ]-------+----------[\]----------------------------( )--------|\n|               |                                                    |\n|  Fill_Valve   |                                                    |\n|-----[ ]-------+                                                    |"
    },
    "conveyor": {
        "title": "3-Stage Conveyor",
        "variables": "SensorStage2, MotorStage1, MotorStage2",
        "st_code": "PROGRAM ConveyorControl\nVAR\n    SensorStage2 : BOOL;\n    MotorStage1  : BOOL;\n    MotorStage2  : BOOL;\nEND_VAR\n\nIF SensorStage2 THEN\n    MotorStage1 := FALSE;\n    MotorStage2 := TRUE;\nELSE\n    MotorStage1 := TRUE;\n    MotorStage2 := FALSE;\nEND_IF;\nEND_PROGRAM",
        "ascii_art": "|     SensorStage2                                     MotorStage1   |\n|----------[\]--------------------------------------------( )--------|\n|                                                                    |\n|     SensorStage2                                     MotorStage2   |\n|----------[ ]--------------------------------------------( )--------|"
    }
}

def generate_playbook(plc, simulator, variables):
    if simulator == "CoDeSys SoftMotion" and plc in ["Siemens TIA Portal", "Rockwell Studio 5000"]:
        return f"### ⚠️ Architecture Conflict Detected\n\n**{plc}** cannot be natively bridged to **{simulator}**. \nCoDeSys SoftMotion is an internal CNC/Motion runtime library, not an external SCADA or physics simulator.\n\n**VHM Copilot Recommendation:** \n* If you want physics simulation for `{plc}`, change your Target Simulator to **Factory I/O**."

    playbook = f"### {plc} & {simulator} Integration Guide\n\n"
    
    if simulator == "Factory I/O":
        if plc == "Siemens TIA Portal":
            playbook += "1. **Start PLCSIM:** In TIA Portal, compile your project and click the 'Start Simulation' icon to launch S7-PLCSIM.\n"
            playbook += "2. **Factory I/O Config:** Open Factory I/O, navigate to `File > Drivers`.\n"
            playbook += "3. **Select Driver:** Choose **Siemens S7-PLCSIM** from the dropdown menu.\n"
        elif plc == "Rockwell Studio 5000":
            playbook += "1. **RSLinx Setup:** Ensure RSLinx Classic or FactoryTalk Linx is running and your virtual Logix controller is visible on the network.\n"
            playbook += "2. **Factory I/O Config:** Open Factory I/O, navigate to `File > Drivers`.\n"
            playbook += "3. **Select Driver:** Choose **Allen-Bradley Logix5000** and enter your Emulate/Echo IP address.\n"
        elif plc == "OpenPLC":
            playbook += "1. **Modbus Server:** Ensure your OpenPLC runtime is active and Modbus TCP Server is enabled on port 502.\n"
            playbook += "2. **Factory I/O Config:** Open Factory I/O, navigate to `File > Drivers`.\n"
            playbook += "3. **Select Driver:** Choose **Modbus TCP/IP Client**, enter `127.0.0.1` as the Host.\n"
        elif plc == "Beckhoff TwinCAT":
            playbook += "1. **OPC UA:** In TwinCAT 3, add the TF6100 OPC UA Server extension and activate your configuration.\n"
            playbook += "2. **Factory I/O Config:** Open Factory I/O, navigate to `File > Drivers`.\n"
            playbook += "3. **Select Driver:** Choose **OPC UA Client**, click 'Configuration', and browse for your TwinCAT endpoint.\n"
        playbook += f"4. **Map Tags:** Drag and drop the following variables to the corresponding I/O blocks: `{variables}`.\n"

    elif simulator == "Ignition":
        playbook += "1. **Open Gateway:** Open your web browser and log into the Ignition Gateway webpage (`localhost:8088`).\n"
        playbook += "2. **Device Connections:** Navigate to `Config > OPC UA > Device Connections`.\n"
        playbook += "3. **Create Connection:** Click 'Create new Device'.\n"
        if plc == "Siemens TIA Portal":
            playbook += "4. **Select Driver:** Choose **Siemens S7-1200/S7-1500** and enter the PLC's IP address.\n"
        elif plc == "Rockwell Studio 5000":
            playbook += "4. **Select Driver:** Choose **Allen-Bradley Logix Driver** and map the IP path.\n"
        elif plc == "OpenPLC":
            playbook += "4. **Select Driver:** Choose **Modbus TCP** and configure the register offsets.\n"
        elif plc == "Beckhoff TwinCAT":
            playbook += "4. **Select Driver:** Choose **Beckhoff ADS** or **OPC UA** and enter your AMS Net ID.\n"
        playbook += f"5. **Designer Mapping:** Open Ignition Designer, go to the Tag Browser, and drag `{variables}` onto your SCADA displays.\n"

    playbook += f"\n6. **Import XML:** Click the 'Export PLCopen XML' button below, and import the generated logic into your {plc} environment."
    return playbook


# --- MAIN APP LAYOUT ---
st.title("VHM Universal Bridge 🌉")
st.markdown("Speak logic. Output standard code. Bridge any hardware.")

with st.sidebar:
    st.markdown(f"<div class='credit-box'>Credits Remaining: {st.session_state.credits}</div>", unsafe_allow_html=True)
    st.header("Hardware Setup")
    target_plc = st.selectbox("Target PLC", ["Siemens TIA Portal", "Rockwell Studio 5000", "OpenPLC", "Beckhoff TwinCAT"])
    target_sim = st.selectbox("Target Simulator", ["Factory I/O", "Ignition", "CoDeSys SoftMotion"])
    
    st.divider()
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# Welcome / Supported Commands Block
st.markdown("""
<div class='demo-commands'>
    <h4>⚡ Supported MVP Commands</h4>
    <p>Please note: This MVP is currently restricted to three predefined scenarios. Copy and paste any of the following commands into the chat below to test the platform:</p>
    <ul>
        <li><code>Build a single stage latching circuit for a motor</code></li>
        <li><code>Design a water tank level control system</code></li>
        <li><code>Create logic for a 3-stage conveyor belt</code></li>
    </ul>
</div>
""", unsafe_allow_html=True)
st.write("") # Spacer

user_prompt = st.chat_input("Paste a command from above here...")

if user_prompt:
    with st.chat_message("user"):
        st.write(user_prompt)

    with st.chat_message("assistant"):
        scenario_key = None
        prompt_lower = user_prompt.lower()
        
        if "latch" in prompt_lower or "starter" in prompt_lower:
            scenario_key = "latch"
        elif "tank" in prompt_lower or "level" in prompt_lower:
            scenario_key = "tank"
        elif "conveyor" in prompt_lower:
            scenario_key = "conveyor"

        if scenario_key:
            data = SCENARIOS[scenario_key]
            
            with st.spinner(f"Compiling {data['title']} for {target_plc} and {target_sim}..."):
                time.sleep(1.5) 
            
            # Deduct Credits
            st.session_state.credits -= 15
            
            st.success(f"Successfully bridged logic for {target_plc} and {target_sim}. (15 Credits Used)")
            
            tab1, tab2, tab3 = st.tabs(["Structured Text", "Ladder Logic", "Integration Playbook"])
            
            with tab1:
                st.code(data["st_code"], language="pascal")
                st.button("Export PLCopen XML", key=f"btn_{scenario_key}") 
                
            with tab2:
                st.code(data["ascii_art"], language="text")
                    
            with tab3:
                dynamic_text = generate_playbook(target_plc, target_sim, data["variables"])
                st.markdown(dynamic_text)
                
        else:
            st.warning("I couldn't detect a supported test scenario. Please refer to the supported MVP commands listed above.")