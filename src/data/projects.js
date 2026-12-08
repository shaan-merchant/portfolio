// All project content lives here. To add a project, copy one entry and edit it.
// Images and videos go in public/images and public/videos.

export const projects = [
  {
    slug: 'can-integration',
    title: 'CAN Integration',
    org: 'Iwa Robotics',
    nda: true,
    ndaNote: 'Parts of this project are under NDA, so specifics beyond this overview aren’t shared. Happy to discuss what I can in an interview.',
    summary:
      'Brought ESCs, GPS, and sensor payloads onto CAN and designed a 15-port CAN splitter PCB, enabling motor health monitoring, RPM telemetry, diagnostics, and automated agentic aircraft checks.',
    card: '/images/can-card-loop.jpg',
    cardVideo: '/videos/can-card.mp4',
    timeline: 'Fall 2026',
    tags: ['CAN', 'PCB Design', 'Autodesk Fusion', 'ESCs', 'Telemetry', 'Diagnostics', 'Crimping', 'Soldering', 'Multimeter', 'Dashboard', 'Agentic AI'],
    sections: [
      {
        label: 'Problem',
        text: 'Test flights lacked diagnostics and data. The goal was to pull richer telemetry from the motors, such as current draw, to monitor the health of our aircraft.',
      },
      {
        label: 'Approach',
        text: 'Configured the CAN protocol on the ESCs, GPS, and sensor payloads to bring them onto a shared bus. Designed a 15-port CAN splitter PCB in Autodesk Fusion to broaden communication across the GPS, motors, and sensors, and built the harnesses through crimping, connector fabrication, and soldering. Developed a dashboard on the live response portal that runs automated agentic aircraft checks from the CAN telemetry.',
      },
      {
        label: 'Testing',
        text: 'Verified every power and CAN connection with a DMM, confirming the solder joints were sound with no shorts. All checks passed.',
      },
      {
        label: 'Result',
        text: 'Reduced signal noise and enabled motor health monitoring, RPM telemetry, and diagnostics on our aircraft, with automated agentic aircraft checks on the live response portal.',
      },
    ],
    media: [],
  },
  {
    slug: 'drone-sensor-payload',
    title: 'Drone Sensor Payload',
    org: 'Iwa Robotics',
    nda: true,
    ndaNote: 'Parts of this project are under NDA, so no photos or specifics beyond this overview are shared. Happy to discuss what I can in an interview.',
    summary:
      'Raspberry Pi based sensor payload for a drone with a live data GUI and wireless alerts, from systems engineering through field testing. Details under NDA.',
    card: '/images/drone-payload-card.svg',
    cardVideo: '/videos/drone-payload-card.mp4',
    timeline: 'Fall 2026',
    tags: ['Raspberry Pi', 'I2C', 'Sensor Fusion', 'JavaScript', 'GUI Development', 'Data Logging', 'Fusion 360', 'Field Testing'],
    sections: [
      {
        label: 'Overview',
        text: 'Drone sensor payload developed during my co-op at Iwa Robotics. Details are under NDA, so this summary covers my role and process.',
      },
      {
        label: 'My Role',
        text: 'Handled systems engineering from requirements through integration on the drone. Built the system around a Raspberry Pi, using I2C to communicate with the onboard sensors.',
      },
      {
        label: 'Build',
        text: 'Assembled and debugged the electronics through soldering and multimeter testing, and used Fusion 360 and 3D printing to mount the hardware to the drone.',
      },
      {
        label: 'Software',
        text: 'Developed a JavaScript GUI that displays live sensor data in graphs with data logging, and a wireless alert system integrated with Iwa’s platform. Used Claude Code to accelerate development.',
      },
      {
        label: 'Testing',
        text: 'Tested and calibrated the system on the drone through field testing, applying sensor fusion to combine readings from multiple sensors into reliable data.',
      },
    ],
    media: [],
  },
  {
    slug: 'drone-gimbal',
    title: '3-Axis Drone Gimbal',
    org: 'Iwa Robotics',
    nda: true,
    ndaNote: 'Parts of this project are under NDA, so no photos, CAD, or component names are shared. Happy to discuss what I can in an interview.',
    summary:
      'Brushless 3-axis gimbal that stabilizes drone video in flight. NDAA compliant at roughly 60% lower cost than a store-bought gimbal.',
    card: '/images/gimbal-card.svg',
    cardVideo: '/videos/gimbal-card.mp4',
    timeline: 'Fall 2026 · In development',
    tags: ['Fusion 360', '3D Printing', 'PCB Design', 'MIPI CSI', 'PID Control', 'Python', 'NVIDIA Jetson', 'I2C', 'NDAA Compliance'],
    sections: [
      {
        label: 'Problem',
        text: 'Stabilize drone camera video in flight and deliver the feed to both the flight controller and an NVIDIA Jetson for onboard processing. The design had to be NDAA compliant, and store-bought gimbals that met these requirements were costly.',
      },
      {
        label: 'Prototyping',
        text: 'Designed the system end to end, scoping both the electronics and mechanical design. Modeled the gimbal in Fusion 360 and built a 3D printed prototype, which revealed the key challenge: routing wiring internally while allowing continuous rotation.',
      },
      {
        label: 'Current Design',
        text: 'Redesigned around brushless gimbal motors with through holes, routing power and signal lines for the motors, encoders, IMU, and cameras internally through the frame. A 3-axis gimbal controller connects the IMU, encoders, and motor drivers over I2C, and a custom 4-layer PCB I designed handles MIPI CSI integration between the cameras and the Jetson.',
      },
      {
        label: 'Result',
        text: 'Developed a Python PID simulation tool with Claude Code to determine starting gains for each axis, reducing vibration and jitter. Reduced cost by roughly 60% compared to a store-bought gimbal.',
      },
      {
        label: 'Next Steps',
        text: 'Integrate the system and tune the simulated gains on hardware.',
      },
    ],
    media: [],
  },
  {
    slug: 'webnote',
    title: 'Webnote E-Paper Assistant',
    org: 'Personal Project',
    summary:
      'Spider-Man inspired ESP32-S3 e-paper desk assistant that shows my calendar, Notion to-dos, Spotify album art, and gym and reading habits, with a hold to talk voice agent powered by the Claude API.',
    card: '/images/webnote-card-wide.jpg',
    cardVideo: '/videos/webnote-card-wide.mp4',
    timeline: 'Dec 2026 · In development',
    tags: ['ESP32-S3', 'C++', 'E-Paper', 'I2S Audio', 'Deep Sleep', 'Python', 'Claude API', 'Agentic AI', 'Whisper', 'Piper TTS', 'Notion API', 'Spotify API', 'Claude Code'],
    sections: [
      {
        label: 'Problem',
        text: 'I wanted one glanceable screen on my desk for my day, instead of opening separate apps for my calendar, to-dos, music, and habits, and a way to ask it questions hands free. The design is inspired by my favorite comic book character, Spider-Man, with a comic panel sleep screen and web and spider icons on the dashboard.',
      },
      {
        label: 'Hardware & Firmware',
        text: 'Built on an ESP32-S3 board with a 1.54 inch e-paper display. Wrote the C++ firmware with Claude Code, using GxEPD2 to draw the dashboard, ArduinoJson to parse server data, the ES8311 audio codec over I2S for the microphone and speaker, and deep sleep to save battery between refreshes.',
      },
      {
        label: 'Dashboard',
        text: 'The screen shows upcoming calendar events, to-dos pulled from Notion, the cover of the album I’m playing, pulled from the Spotify API, and gym and reading habit trackers that sync through the Notion API.',
      },
      {
        label: 'Voice Agent',
        text: 'Holding the BOOT button records a voice question and sends it to a Python server. Whisper turns it into text, then the Claude API uses tools to look up my to-dos and calendar and writes both the on-screen answer and a short spoken reply. Piper turns that reply into speech, and the board draws the answer and plays the audio.',
      },
      {
        label: 'Next Steps',
        text: 'Fix slow first connections after the board sits idle with a Wi-Fi keep-alive, and move the server to the cloud so the device works without my laptop.',
      },
    ],
    mockup: 'webnote',
    media: [
      { type: 'video', src: '/videos/webnote-demo.mp4', poster: '/videos/webnote-demo.jpg', caption: 'Waking from the Spider-Man sleep screen to the dashboard (volume up)' },
      { type: 'image', src: '/images/webnote-sunset.jpg', caption: 'Out at the beach at sunset, with the day’s schedule on the e-paper' },
      { type: 'image', src: '/images/webnote-calendar.jpg', caption: 'Weekly calendar view' },
      { type: 'image', src: '/images/webnote-gym.jpg', caption: 'Monthly gym habit tracker' },
    ],
    links: [
      { label: 'GitHub', href: 'https://github.com/shaan-merchant/webnote' },
    ],
  },
  {
    slug: 'moteus-n1-interface-pcb',
    title: 'Moteus N1 Interface PCB',
    org: 'NURover',
    summary:
      'Compact Moteus N1 adapter PCB integrating MR30/JST GH power breakouts, dual thermistor sensing with comparator based selection, and PWM.',
    card: '/images/moteus-card.jpg',
    timeline: 'Jan to Feb 2026',
    tags: ['KiCad', 'PCB Design', 'Analog', 'Oscilloscope', 'Multimeter', 'Soldering', 'Crimping'],
    sections: [
      {
        label: 'Problem',
        text: 'The Moteus N1 motor controller cannot directly interpret dual thermistor outputs from the ILM motor on the rover arm, and the existing power connectors are bulky, disorganized, and inefficiently integrated.',
      },
      {
        label: 'Prototype',
        text: 'Developed a complete schematic in KiCad, incorporating op-amp comparators, an analog multiplexer, resistor voltage dividers, low-dropout regulators, JST connectors, and MR30/XT30 power interfaces, into a well-organized 4-layer PCB layout.',
      },
      {
        label: 'Current Design',
        text: 'Assembled and soldered all components onto the PCB. The op-amp operates as a comparator to determine the higher of the two motor thermistor readings, which is then scaled via a voltage divider to match the Moteus input range. An analog multiplexer routes this conditioned temperature signal to the Moteus, while MR30 and XT30 connectors handle 24 V motor power. Additional JST connectors provide regulated 5 V and 8 V PWM-capable outputs for fans and a potentiometer via onboard LDOs.',
      },
      {
        label: 'Testing',
        text: 'Tested the assembled board with an oscilloscope and DMM, checking the power rails, PWM outputs, and motor phase signals. Testing was successful, and the board works as designed.',
      },
    ],
    media: [
      { type: 'image', src: '/images/moteus-schematic.jpg', caption: 'KiCad schematic' },
      { type: 'image', src: '/images/moteus-layout.jpg', caption: '4-layer PCB layout' },
      { type: 'pair', items: [
        { src: '/images/moteus-board.jpg', caption: 'Top side, with the MR30 power connector and JST sensor headers' },
        { src: '/images/moteus-board-bottom.jpg', caption: 'Bottom side, with the surface-mount components' },
      ] },
      { type: 'image', src: '/images/moteus-assembled.jpg', caption: 'Assembled board on the ILM motor' },
    ],
  },
  {
    slug: 'martian-soil-drill',
    title: 'Martian Soil Drill',
    org: 'NURover',
    summary:
      'Auger soil sampling system designed in SolidWorks and built with FDM/SLS 3D printing and CNC machining for the University Rover Challenge.',
    card: '/images/auger-card-field.jpg',
    cardVideo: '/videos/auger-card-field.mp4',
    timeline: 'Jan to Mar 2025',
    tags: ['SolidWorks', '3D Printing', 'CNC', 'Rapid Prototyping', 'Mechanical Design', 'STM32', 'Sensor Integration'],
    sections: [
      {
        label: 'Problem',
        text: 'Obtain and enclose a 5 gram soil sample 10 cm deep into simulated Martian soil. Measure temperature and humidity. Total weight below 1.5 kg.',
      },
      {
        label: 'Prototyping',
        text: 'The previous iteration, based on typical soil augers, failed to contain small, dry grains of sand. A threaded tube was 3D printed and tested, but faced the same issue. Separate tubes of varying materials (PETG, aluminum, steel) were tested for optimal weight to performance efficiency. FDM and SLS 3D prints were tested rigorously to meet weight constraints.',
      },
      {
        label: 'Current Design',
        text: 'A small diameter steel tube is driven into the ground via a lead screw housed in an aluminum extrusion mounted to the rover chassis. A brushed motor with a planetary gearbox provides linear motion, while a second motor rotates the tube to aid soil penetration.',
      },
      {
        label: 'Result',
        text: 'The system successfully collects a 5 gram sample from a 10 cm range. To ensure reliable sample collection, a servo cap seals the tube, preventing vibration induced disturbance. Dual humidity and temperature sensors measure soil moisture and temperature. Total system weight came in 200 grams under the maximum. The auger was deployed in the life detection mission at the University Rover Challenge in Utah, earning a 3rd place finish.',
      },
    ],
    media: [
      { type: 'image', src: '/images/auger-drawing.png', caption: 'SolidWorks drawing: top, front, side and expanded views' },
      { type: 'video', src: '/videos/auger-field.mp4', poster: '/videos/auger-field.jpg', caption: 'Remotely operating the auger on the rover at the University Rover Challenge in Utah' },
      { type: 'video', src: '/videos/auger-demo.mp4', poster: '/videos/auger-demo.jpg', caption: 'Auger test run' },
      { type: 'image', src: '/images/auger-test.jpg', caption: 'Bench testing the sample collection' },
      {
        type: 'embed',
        src: 'https://docs.google.com/presentation/d/1reDm3vHrUkFBi7VBBymIzAw7wFAnuNQunYwdLdTuwRs/embed?slide=2&start=false',
        caption: 'Auger SolidWorks exploded view',
      },
    ],
  },
  {
    slug: 'hexapod',
    mediaSide: true,
    title: 'Hexapod Spyder Robot',
    org: 'Embedded Systems',
    summary: 'Coded and deployed FPGA and C++ firmware onto a hexapod robot, driving 18 servo motors for control and movement.',
    card: '/images/hexapod-card-walk.jpg',
    cardVideo: '/videos/hexapod-card.mp4',
    timeline: 'May to June 2025',
    tags: ['FPGA', 'C++', 'Embedded Linux', 'Servo Control', 'Quartus', 'Sensor Integration'],
    sections: [
      {
        label: 'Problem',
        text: 'Develop and deploy firmware onto the DE1-SoC board for the hexapod robot. Drive its 18 servo motors to implement forward, back, left, right, and initialization functionalities.',
      },
      {
        label: 'Prototyping',
        text: 'Designed and implemented a memory-mapped FPGA servo control circuit on the DE1-SoC FPGA platform. Leveraged the on-board processor to develop an object-oriented C++ control architecture running on embedded Linux. Integrated an obstacle avoidance sensor for basic perception mapping, and validated motion performance by testing multiple servo positions to tune optimal movement profiles.',
      },
      {
        label: 'Result',
        text: 'Successfully implemented and validated multiple servo movement functions. Later selected as a teaching assistant, instructing 90+ students in FPGA circuit design and embedded systems development, and authored 10 original lab assignments on PWM motor control and sensor integration that were adopted into the course curriculum.',
      },
    ],
    media: [
      { type: 'video', src: '/videos/hexapod-demo.mp4', poster: '/videos/hexapod-demo.jpg', caption: 'Hexapod Walking Student Demo' },
    ],
  },
  {
    slug: 'frc',
    title: 'FIRST Robotics Competition',
    org: 'FRC Team 2638',
    summary: 'Led mechanical, electrical, and software integration for 5 mechanisms as Team Build and Design Lead.',
    card: '/images/frc-card-shot.jpg',
    cardVideo: '/videos/frc-card.mp4',
    timeline: 'Jan to Aug 2024',
    tags: ['Leadership', 'Mechanical', 'Integration'],
    sections: [
      {
        label: 'Overview',
        text: 'As Build and Design Lead of a 130+ member FIRST Robotics team, oversaw the Build, Systems, and Competition divisions, coordinating execution and technical decisions across teams. Directed the design and fabrication of a cascading elevator and disc shooter, and drove mechanical, electrical, and software integration for the 2024 robot.',
      },
      {
        label: 'Result',
        text: 'Drove competitive and leadership excellence, qualifying for 4 consecutive FIRST World Championships and earning the FIRST Dean’s List Award (top 10 of 80,000+ globally).',
      },
    ],
    media: [
      { type: 'image', src: '/images/frc-cad.jpg', caption: '2024 robot CAD' },
      { type: 'video', src: '/videos/frc-robot-1.mp4', poster: '/videos/frc-robot-1.jpg', caption: '2024 competition robot' },
      { type: 'video', src: '/videos/frc-robot-2.mp4', poster: '/videos/frc-robot-2.jpg', caption: 'Intake and shooter test' },
      { type: 'image', src: '/images/frc-robot.jpg', caption: 'Cascading elevator' },
      { type: 'image', src: '/images/frc-deans-list.jpg', caption: 'FIRST Dean’s List Award' },
    ],
  },
  {
    slug: 'ecg-sensor',
    title: 'ECG Sensor Circuit',
    org: 'Circuits & Signals',
    summary: 'Built an ECG front end on a breadboard, with an instrumentation amplifier, active high-pass and low-pass filters, and A/D conversion into MATLAB.',
    card: '/images/ecg-card.jpg',
    timeline: 'Fall 2025',
    tags: ['Oscilloscope', 'Analog Filtering', 'Op Amps', 'Instrumentation Amplifier', 'A/D Conversion', 'MATLAB', 'Breadboarding'],
    sections: [
      {
        label: 'Problem',
        text: 'The raw output of the AD627 instrumentation amplifier buried the heartbeat under high-frequency noise, DC offsets from the electrode contacts, and 60 Hz interference from power lines. The goal was a clean ECG scaled to fill the ±1.5 V supply rails without saturating, ready for a 14-bit A/D.',
      },
      {
        label: 'Design',
        text: 'Designed an active first-order high-pass filter on an LT1490 op amp to strip the DC component, followed by low-pass filtering to remove high-frequency noise before sampling and prevent aliasing. Spread the gain across the filter stages so the DC offset could not saturate the first stage, and twisted the electrode leads to cut magnetic pickup.',
      },
      {
        label: 'Testing',
        text: 'Validated each filter with a Keysight waveform generator and oscilloscope, sweeping sine inputs through the passband, corner, and stopband to measure the cutoff frequencies against the design. Then placed BIOPAC electrodes on the forearms and tuned the gain resistors until the ECG filled the rails.',
      },
      {
        label: 'Result',
        text: 'Acquired 10-second ECG traces in MATLAB through an NI USB-6001 at different heart rates, and plotted them in volts both at the A/D and referred back to the electrodes.',
      },
    ],
    media: [
      { type: 'pair', items: [
        { src: '/images/ecg-noisy.jpg', caption: 'Before filtering, buried in high-frequency noise' },
        { src: '/images/ecg-filtered.jpg', caption: 'After filtering, heartbeats clear of the noise' },
      ] },
      { type: 'image', src: '/images/ecg-bench.jpg', caption: 'Bench setup: breadboard circuit, waveform generator, and oscilloscope' },
    ],
  },
  {
    slug: 'daignose',
    title: 'dAIgnose',
    org: 'ML + DL',
    summary: 'Trained and validated five machine learning and deep learning models to detect early indicators of lung cancer and strokes.',
    card: '/images/daignose-card.jpg',
    timeline: 'Sept 2022 to Jan 2024',
    tags: ['TensorFlow', 'scikit-learn', 'Flask'],
    sections: [
      {
        label: 'Problem',
        text: 'Lung cancer and stroke are among the leading causes of death worldwide, with survival and recovery outcomes highly dependent on early diagnosis. Delayed detection often results in limited treatment options, increased mortality, and long term disability. Improving early detection enables timely intervention, reduces healthcare costs, and significantly increases patient survival and quality of life.',
      },
      {
        label: 'Prototyping',
        text: 'Developed and trained multiple machine learning and deep learning models on 50,000+ record clinical datasets, including K-nearest neighbor, support vector machine, decision tree, and a TensorFlow based neural network, to predict lung cancer and stroke risk. Conducted a comparative performance analysis using quantitative evaluation metrics to identify the most effective model.',
      },
      {
        label: 'Result',
        text: 'The decision tree model achieved 96.8% accuracy. Deployed the model into a user facing web application built with Flask, HTML, and CSS, enabling accessible and practical health risk prediction. Awarded $1,750 in grants from regional and national competitions.',
      },
    ],
    media: [{ type: 'image', src: '/images/daignose-poster.jpg', caption: 'Research poster' }],
    links: [
      { label: 'Lung Cancer Notebook', href: 'https://colab.research.google.com/drive/1uOsO_R9qx-ysft3MIhcM1ziwbopzJtU0?usp=sharing' },
      { label: 'Stroke Notebook', href: 'https://colab.research.google.com/drive/1Ipwe60ohc1Jr_CAn6bMYcOvDLgOVsyg5?usp=sharing' },
    ],
  },
  {
    slug: 'plant-guardian',
    title: 'Plant Guardian',
    org: 'ML + DL',
    summary: 'Autonomous system that detects plant diseases and texts farmers the crop location and treatment options.',
    card: '/images/plant-guardian-card.jpg',
    timeline: 'Sept 2023 to Aug 2024',
    tags: ['CNN', 'Jetson Nano', 'YOLO'],
    sections: [
      {
        label: 'Problem',
        text: 'Identified infection driven crop loss as a key contributor to food scarcity by facilitating discussions with farmers from rural India. Pests and infections are responsible for 40% of crop loss, and it is difficult for farmers in developing countries to identify and protect crops.',
      },
      {
        label: 'Prototyping',
        text: 'Utilized TensorFlow libraries to develop and train a convolutional neural network capable of classifying 5 plant diseases from a 2,600+ image dataset. Deployed onto an NVIDIA Jetson Nano for live inferencing using TensorFlow Lite and YOLOv8. Developed a CAD system containing a USB camera, a GPS and SMS module, and a battery pack.',
      },
      {
        label: 'Result',
        text: 'The neural network performed classification with 99.54% accuracy and 0.0153 loss. The system successfully identified blight in tomato crops and sent a text message with the crop location and treatment options. Awarded $600 in grants from regional competitions and received EPA Merit Award.',
      },
    ],
    media: [{ type: 'image', src: '/images/plant-guardian-poster.jpg', caption: 'Research poster' }],
  },
];

// How the Projects grid is grouped, in display order. Every project slug should appear once.
export const projectGroups = [
  {
    name: 'Robotics',
    blurb: 'Drones, rovers, legged robots and competition robots, from mechanisms and PCBs to firmware and control.',
    slugs: ['drone-gimbal', 'can-integration', 'drone-sensor-payload', 'moteus-n1-interface-pcb', 'martian-soil-drill', 'hexapod', 'frc'],
  },
  {
    name: 'Embedded & AI',
    blurb: 'Devices and models built on the same stack: microcontrollers, edge AI and agents.',
    slugs: ['webnote', 'plant-guardian', 'daignose'],
  },
];
