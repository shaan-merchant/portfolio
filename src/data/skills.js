// Skills grid on the home page, based on the resume's Technical Skills.
// `match` lists project tags (or words in a project's write up) that count as using the skill.
// A skill with matching projects becomes a filter chip for the Projects grid.

export const skillGroups = [
  {
    ref: 'U1',
    name: 'Design & CAD',
    skills: [
      { name: 'KiCad' },
      { name: 'Autodesk Fusion', match: ['Fusion 360', 'Autodesk Fusion'] },
      { name: 'SolidWorks' },
      { name: 'LTspice' },
      { name: 'PCB Design' },
      { name: 'FPGA Development', match: ['FPGA'] },
      { name: 'SystemVerilog' },
    ],
  },
  {
    ref: 'U2',
    name: 'Fabrication & Test',
    skills: [
      { name: 'Oscilloscope' },
      { name: 'DMM', match: ['Multimeter', 'multimeter'] },
      { name: 'Soldering', match: ['Soldering', 'soldering'] },
      { name: 'Crimping', match: ['Crimping', 'crimping'] },
      { name: 'FDM/SLA 3D Printing', match: ['3D Printing', '3D printing', '3D printed'] },
      { name: 'Waterjet/Routing CNC', match: ['CNC'] },
      { name: 'Field Testing' },
    ],
  },
  {
    ref: 'U3',
    name: 'Embedded & Protocols',
    skills: [
      { name: 'NVIDIA Jetson', match: ['NVIDIA Jetson', 'Jetson Nano', 'Jetson'] },
      { name: 'ESP32', match: ['ESP32-S3', 'ESP32'] },
      { name: 'Raspberry Pi' },
      { name: 'STM32' },
      { name: 'Arduino' },
      { name: 'CAN' },
      { name: 'I2C' },
      { name: 'MIPI CSI' },
      { name: 'PID Control' },
      { name: 'Embedded Linux' },
    ],
  },
  {
    ref: 'U4',
    name: 'Software & AI',
    skills: [
      { name: 'Python' },
      { name: 'C++' },
      { name: 'JavaScript' },
      { name: 'Java' },
      { name: 'MATLAB' },
      { name: 'TensorFlow' },
      { name: 'OpenCV' },
      { name: 'YOLO' },
      { name: 'Pandas' },
      { name: 'Linux', match: ['Linux', 'Embedded Linux'] },
      { name: 'Git' },
      { name: 'Claude API' },
      { name: 'Claude Code' },
      { name: 'GitHub Copilot' },
    ],
  },
];
