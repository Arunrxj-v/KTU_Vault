# Answer Generation Progress

Updated: 2026-12-18 13:35 UTC

Answers are authored during content preparation and stored permanently in
PostgreSQL. The running application never calls an AI model: "See Answer"
only reveals stored content.

## Overall

| Metric | Value |
|---|---|
| Total eligible questions | 25163 |
| Questions with stored answers | 4997 |
| Answer coverage | **19.9%** |
| Answers requiring review | 0 |
| Human-reviewed answers | 0 |
| Remaining unanswered | 20166 |
| Predicted questions answered | 288 / 921 (31.3%) |
| Open review jobs | 2543 |

## Scheme coverage

| Scheme | Answered | Eligible | Coverage |
|---|---|---|---|
| 2016 | 7070 | 19447 | 36.4% |
| 2019 | 1928 | 13067 | 14.8% |
| 2024 | 8 | 167 | 4.8% |

## Branch coverage

| Branch | Answered | Eligible | Coverage |
|---|---|---|---|
| Artificial Intelligence and Data Science | 597 | 1713 | 34.9% |
| CSE (Cyber Security) | 339 | 642 | 52.8% |
| Civil Engineering | 889 | 4610 | 19.3% |
| Computer Science and Engineering | 3040 | 5902 | 51.5% |
| Electrical and Electronics Engineering | 1226 | 5062 | 24.2% |
| Electronics and Communication Engineering | 1021 | 5004 | 20.4% |
| Mechanical Engineering | 1231 | 5150 | 23.9% |
| Mechatronics Engineering | 655 | 3374 | 19.4% |
| Robotics and Automation | 8 | 1224 | 0.7% |

## Subject coverage

| Subject | Answered | Eligible | Coverage |
|---|---|---|---|
| ADT301 Foundations Of Data Science | 0 | 79 | 0.0% |
| ADT302 Concepts In Big Data Analytics | 0 | 18 | 0.0% |
| ADT402 Business Analytics | 0 | 31 | 0.0% |
| ADT453 Information Extraction And Retrieval | 0 | 23 | 0.0% |
| AIT304 Robotics And Intelligent System | 0 | 52 | 0.0% |
| AIT307 Introduction To Artificial Intelligence | 1 | 73 | 1.4% |
| AIT322 Concepts In Computer Graphics And Image Processing | 1 | 48 | 2.1% |
| AIT362 Programming In R | 0 | 43 | 0.0% |
| AIT401 Foundations Of Deep Learning | 1 | 45 | 2.2% |
| AMT305 Introduction To Machine Learning | 0 | 98 | 0.0% |
| AMT416 Human Computer Interaction | 0 | 25 | 0.0% |
| BT362 Sustainable Energy Processes | 6 | 216 | 2.8% |
| CCT305 Systems & Network Security | 0 | 22 | 0.0% |
| CCT307 Applied Cryptography | 1 | 16 | 6.2% |
| CE201 Mechanics Of Solids | 0 | 111 | 0.0% |
| CE202 Structural Analysis-I | 0 | 66 | 0.0% |
| CE203 Fluid Mechanics-I | 115 | 112 | 102.7% |
| CE204 Construction Technology | 0 | 42 | 0.0% |
| CE205 Engineering Geology | 2 | 71 | 2.8% |
| CE206 Fluid Mechanics Ii | 139 | 134 | 103.7% |
| CE207 Surveying | 0 | 101 | 0.0% |
| CE208 Geotechnical Engineering I | 124 | 114 | 108.8% |
| CE301 Design Of Concrete Structures I | 0 | 79 | 0.0% |
| CE302 Design Of Hydraulic Structures | 0 | 86 | 0.0% |
| CE303 Structural Analysis -Ii | 0 | 45 | 0.0% |
| CE304 Design Of Concrete Structures-Ii | 0 | 35 | 0.0% |
| CE305 Geotechnical Engineering-Ii | 0 | 111 | 0.0% |
| CE306 Computer Programming And Computational Techniques | 3 | 71 | 4.2% |
| CE307 Geomatics | 2 | 64 | 3.1% |
| CE308 Transportation Engineering-1 | 0 | 74 | 0.0% |
| CE309 Water Resources Engineering | 1 | 82 | 1.2% |
| CE361 Advanced Concrete Technology | 1 | 11 | 9.1% |
| CE362 Ground Improvement Techniques | 0 | 32 | 0.0% |
| CE365 Functional Design Of Buildings | 0 | 33 | 0.0% |
| CE366 Traffic Engineering And Management | 0 | 52 | 0.0% |
| CE371 Environment And Pollution | 1 | 34 | 2.9% |
| CE401 Design Of Steel Structures | 0 | 91 | 0.0% |
| CE402 Environmental Engineering-Ii | 1 | 71 | 1.4% |
| CE403 Structural Analysis-Iii | 0 | 57 | 0.0% |
| CE404 Civil Engineering Project Management | 4 | 61 | 6.6% |
| CE405 Environmental Engineering-I | 1 | 61 | 1.6% |
| CE407 Transportation Engineering-I | 2 | 87 | 2.3% |
| CE409 Quantity Surveying And Valuation | 1 | 69 | 1.4% |
| CE465 Geo-Environmental Engineering | 0 | 44 | 0.0% |
| CE469 Environmental Impact Assessment | 0 | 34 | 0.0% |
| CE473 Advanced Computational Techniques And Optimization | 1 | 20 | 5.0% |
| CE474 Municipal Solid Waste Management | 0 | 34 | 0.0% |
| CE482 Environmental Impact Assessment | 0 | 165 | 0.0% |
| CE488 Disaster Management | 0 | 79 | 0.0% |
| CET201 Mechanics Of Solids | 0 | 71 | 0.0% |
| CET202 Engineering Geology | 0 | 86 | 0.0% |
| CET203 Fluid Mechanics And Hydraulics | 0 | 43 | 0.0% |
| CET204 Geotechnical Engineering-1 | 0 | 54 | 0.0% |
| CET205 Surveying & Geomatics | 0 | 51 | 0.0% |
| CET206 Transportation Engineering | 0 | 70 | 0.0% |
| CET301 Structural Analysis-I | 1 | 53 | 1.9% |
| CET302 Structural Analysis-Ii | 1 | 35 | 2.9% |
| CET303 Design Of Concrete Structures | 1 | 77 | 1.3% |
| CET304 Environmental Engineering | 0 | 59 | 0.0% |
| CET305 Geotechnical Engineering-Ii | 0 | 57 | 0.0% |
| CET306 Design Of Hydraulic Structures | 0 | 41 | 0.0% |
| CET307 Hydrology & Water Resources Engineering | 0 | 56 | 0.0% |
| CET309 Construction Technology And Management | 0 | 24 | 0.0% |
| CET352 Advanced Concrete Technology | 1 | 22 | 4.5% |
| CET362 Environmental Impact Assessment | 1 | 17 | 5.9% |
| CET401 Design Of Steel Structures | 1 | 58 | 1.7% |
| CET402 Quantity Surveying And Valuation | 1 | 53 | 1.9% |
| CET415 Environmental Impact Assessment | 1 | 75 | 1.3% |
| CET423 Ground Improvement Techniques | 0 | 80 | 0.0% |
| CET445 Natural Disasters And Mitigation | 1 | 33 | 3.0% |
| CET453 Construction Planning And Management | 0 | 21 | 0.0% |
| CET456 Repair And Rehabilitation Of Buildings | 0 | 51 | 0.0% |
| CET458 Sustainable Construction | 1 | 51 | 2.0% |
| CET464 Air Quality Management | 1 | 51 | 2.0% |
| CET468 Climate Change And Sustainability | 0 | 17 | 0.0% |
| CH307 Computer Programming In C++ | 0 | 12 | 0.0% |
| CS201 Discrete Computational Structures | 176 | 171 | 102.9% |
| CS202 Computer Organisation And Architecture(Cs | 0 | 85 | 0.0% |
| CS203 Switching Theory And Logic Design | 2 | 105 | 1.9% |
| CS204 Operating Systems(Cs) | 139 | 133 | 104.5% |
| CS205 Data Structures | 151 | 143 | 105.6% |
| CS206 Object Oriented Design And Programming(Cs) | 139 | 126 | 110.3% |
| CS207 Electronic Devices And Circuits | 5 | 108 | 4.6% |
| CS208 Principles Of Database Design(Cs | 174 | 157 | 110.8% |
| CS301 Theory Of Computation | 3 | 58 | 5.2% |
| CS302 Design And Analysis Of Algorithms | 1 | 75 | 1.3% |
| CS303 System Software | 2 | 97 | 2.1% |
| CS304 Compiler Design | 2 | 97 | 2.1% |
| CS305 Microprocessors And Microcontrollers | 4 | 78 | 5.1% |
| CS306 Computer Networks | 1 | 101 | 1.0% |
| CS307 Data Communication | 128 | 123 | 104.1% |
| CS308 Software Engineering And Project Management | 1 | 100 | 1.0% |
| CS309 Graph Theory And Combinatorics | 1 | 55 | 1.8% |
| CS352 Comprehensive Exam | 0 | 28 | 0.0% |
| CS361 Soft Computing | 121 | 112 | 108.0% |
| CS364 Mobile Computing | 1 | 48 | 2.1% |
| CS365 Cs 365 Optimization Techniqes | 1 | 29 | 3.4% |
| CS366 Natural Language Processing | 1 | 39 | 2.6% |
| CS367 Logic For Computer Science | 2 | 73 | 2.7% |
| CS368 Web Technologies | 1 | 94 | 1.1% |
| CS401 Computer Graphics | 135 | 120 | 112.5% |
| CS402 Data Mining And Warehousing | 146 | 130 | 112.3% |
| CS403 Programming Paradigms | 144 | 130 | 110.8% |
| CS404 Embedded Systems | 148 | 135 | 109.6% |
| CS405 Computer System Architecture | 148 | 136 | 108.8% |
| CS407 Distributed Computing | 142 | 126 | 112.7% |
| CS409 Cryptography And Network Security | 128 | 119 | 107.6% |
| CS463 Digital Image Processing | 0 | 39 | 0.0% |
| CS465 Bioinformatics | 3 | 107 | 2.8% |
| CS467 Machine Learning | 2 | 105 | 1.9% |
| CS468 Cloud Computing | 1 | 57 | 1.8% |
| CS472 Principles Of Information Security | 143 | 121 | 118.2% |
| CST201 Data Structures | 0 | 90 | 0.0% |
| CST202 Computerorganis Ation And Architecture | 71 | 71 | 100.0% |
| CST203 Logic System Design | 0 | 17 | 0.0% |
| CST204 Database Management Systems | 0 | 58 | 0.0% |
| CST205 Objectoriented Programming Using Java | 0 | 32 | 0.0% |
| CST206 Operating Systems | 67 | 67 | 100.0% |
| CST301 Formal Languages And Automata Theory | 42 | 40 | 105.0% |
| CST302 Compiler Design | 5 | 53 | 9.4% |
| CST303 Computer Networks | 57 | 57 | 100.0% |
| CST304 Computer Graphics And Image Processing | 0 | 48 | 0.0% |
| CST305 System Software | 11 | 11 | 100.0% |
| CST306 Algorithm Analysis And Design | 0 | 30 | 0.0% |
| CST307 Microprocessors And Microcontrollers | 35 | 51 | 68.6% |
| CST309 M A N A G E M E N T O F Software Systems | 31 | 30 | 103.3% |
| CST362 Programming In Python | 1 | 92 | 1.1% |
| CST401 Artificial Intelligence | 0 | 52 | 0.0% |
| CST402 Distributed Computing | 67 | 65 | 103.1% |
| CST413 Machine Learning | 0 | 48 | 0.0% |
| CST423 Cloud Computing | 1 | 52 | 1.9% |
| CST428 Blockchain Technologies | 0 | 31 | 0.0% |
| CST433 Security In Computing | 1 | 35 | 2.9% |
| CST438 Image Processing Technique | 2 | 44 | 4.5% |
| CST444 Soft Computing | 0 | 43 | 0.0% |
| CST454 Fuzzy Set Theory And Applications | 0 | 46 | 0.0% |
| CST458 Software Testing | 2 | 38 | 5.3% |
| CST463 Web Programming | 1 | 67 | 1.5% |
| CST464 Embedded Systems | 1 | 41 | 2.4% |
| CST466 Data Mining | 0 | 36 | 0.0% |
| CST473 Natural Language Processing | 1 | 46 | 2.2% |
| CST476 Mobile Computing | 0 | 46 | 0.0% |
| EC201 Network Theory | 1 | 92 | 1.1% |
| EC202 Signals & Systems | 116 | 113 | 102.7% |
| EC203 Solid State Devices | 122 | 117 | 104.3% |
| EC204 Analog Integrated Circuits(Ae | 1 | 81 | 1.2% |
| EC205 Electronic Circuits(Ec | 2 | 65 | 3.1% |
| EC206 Computer Organisation | 0 | 87 | 0.0% |
| EC207 Logic Circuit Design | 1 | 98 | 1.0% |
| EC208 Analog Communication Engineering | 1 | 78 | 1.3% |
| EC209 Analog Electronics(Mc) | 6 | 218 | 2.8% |
| EC212 Linear Integrated Circuits And Digital Electronics(Mc) | 2 | 134 | 1.5% |
| EC301 Digital Signal Processing | 0 | 66 | 0.0% |
| EC302 Digital Communication | 0 | 77 | 0.0% |
| EC303 Applied Electromagnetic Theory | 0 | 71 | 0.0% |
| EC304 Vlsi | 0 | 60 | 0.0% |
| EC305 Microprocessors & Microcontrollers | 0 | 86 | 0.0% |
| EC306 Antenna & Wave Propagation | 2 | 51 | 3.9% |
| EC307 Power Electronics & Instrumentation | 2 | 95 | 2.1% |
| EC308 Embedded Systems | 0 | 82 | 0.0% |
| EC312 Object Oriented Programmimng | 1 | 96 | 1.0% |
| EC360 Soft Computing | 0 | 24 | 0.0% |
| EC361 Digital System Design | 0 | 15 | 0.0% |
| EC363 Optimization Techniques | 0 | 61 | 0.0% |
| EC365 Biomedical Engineering | 0 | 67 | 0.0% |
| EC368 Robotics | 0 | 40 | 0.0% |
| EC370 Digital Image Processing | 1 | 108 | 0.9% |
| EC401 Information Theory & Coding | 154 | 148 | 104.1% |
| EC402 Nanoelectronics | 2 | 50 | 4.0% |
| EC403 Microwave & Radar Engineering | 0 | 97 | 0.0% |
| EC404 Advanced Communication Systems | 0 | 62 | 0.0% |
| EC405 Optical Communication | 2 | 90 | 2.2% |
| EC407 Computer Communication | 3 | 49 | 6.1% |
| EC409 Control Systems | 0 | 61 | 0.0% |
| EC461 Microwave Devices And Circuits | 0 | 30 | 0.0% |
| EC462 Mixed Signal Circuit Design | 0 | 22 | 0.0% |
| EC468 Secure Communication | 0 | 54 | 0.0% |
| EC469 Opto Electronic Devices | 1 | 69 | 1.4% |
| EC482 Biomedical Engineering | 0 | 30 | 0.0% |
| ECT201 Solid State Devices | 0 | 96 | 0.0% |
| ECT202 Analog Circuits | 1 | 78 | 1.3% |
| ECT203 Logic Circuit Design | 0 | 102 | 0.0% |
| ECT204 Signals And Systems | 0 | 69 | 0.0% |
| ECT205 Network Theory | 0 | 96 | 0.0% |
| ECT206 Computer Architecture And Microcontrollers | 2 | 83 | 2.4% |
| ECT301 Linear Integrated Circuits | 0 | 76 | 0.0% |
| ECT302 Electromagnetics | 0 | 75 | 0.0% |
| ECT303 Digital Signal Processing | 0 | 86 | 0.0% |
| ECT304 Vlsi Circuit Design | 0 | 73 | 0.0% |
| ECT305 Analog And Digital Communication | 0 | 40 | 0.0% |
| ECT306 Information Theory And Coding | 0 | 78 | 0.0% |
| ECT307 Control Systems | 0 | 42 | 0.0% |
| ECT312 Digital System Design | 0 | 13 | 0.0% |
| ECT322 Power Electronics | 0 | 54 | 0.0% |
| ECT352 Digital Image Processing | 2 | 60 | 3.3% |
| ECT401 Microwaves And Antennas | 1 | 66 | 1.5% |
| ECT402 Wireless Communicaton | 1 | 65 | 1.5% |
| ECT413 Optical Fiber Communication | 1 | 15 | 6.7% |
| ECT414 Biomedical Engineering | 0 | 43 | 0.0% |
| ECT434 Secure Communication | 1 | 20 | 5.0% |
| ECT443 Instrumentation | 1 | 47 | 2.1% |
| ECT456 Speech And Audio Processing | 0 | 43 | 0.0% |
| ECT468 Renewable Energy Systems | 0 | 41 | 0.0% |
| EE201 Circuits And Networks | 3 | 64 | 4.7% |
| EE202 Synchronous And Induction Machines | 0 | 75 | 0.0% |
| EE203 Analog Electronic Circuits | 133 | 129 | 103.1% |
| EE204 Digital Electronics And Logic Design | 0 | 76 | 0.0% |
| EE205 Dc Machines And Transformers | 3 | 106 | 2.8% |
| EE206 Material Science | 0 | 87 | 0.0% |
| EE207 Computer Programming | 146 | 135 | 108.1% |
| EE208 Measurements And Instrumentation | 3 | 62 | 4.8% |
| EE209 Electrical Technology | 0 | 108 | 0.0% |
| EE301 Power Generation | 2 | 85 | 2.4% |
| EE302 Electromagnetics | 0 | 97 | 0.0% |
| EE303 Linear Control Systems | 2 | 62 | 3.2% |
| EE304 Advanced Control Theory | 2 | 61 | 3.3% |
| EE305 Power Electronics | 144 | 138 | 104.3% |
| EE306 Power System Analysis | 2 | 83 | 2.4% |
| EE307 Signal And Systems | 1 | 88 | 1.1% |
| EE308 Electric Drives | 125 | 122 | 102.5% |
| EE309 Microprocessor And Embedded Systems | 1 | 82 | 1.2% |
| EE311 Electrical Drives & Control For Automation | 0 | 218 | 0.0% |
| EE365 Digital System Design | 1 | 11 | 9.1% |
| EE366 Illumination Technology | 1 | 46 | 2.2% |
| EE367 New And Renewable Sources Of Energy | 1 | 65 | 1.5% |
| EE369 High Voltage Engineering | 1 | 43 | 2.3% |
| EE372 Biomedical Instrumentation | 0 | 54 | 0.0% |
| EE401 Electronic Communication | 140 | 132 | 106.1% |
| EE402 Special Electrical Machines | 0 | 83 | 0.0% |
| EE403 Distributed Generation And Smart Grids | 1 | 67 | 1.5% |
| EE404 Industrial Instrumentation And Automation | 5 | 95 | 5.3% |
| EE405 Electrical System Design | 4 | 83 | 4.8% |
| EE407 Digital Signal Processing | 2 | 77 | 2.6% |
| EE409 Electrical Machine Design | 0 | 84 | 0.0% |
| EE465 Power Quality | 3 | 87 | 3.4% |
| EE469 Electric And Hybrid Vehicles | 2 | 67 | 3.0% |
| EE474 Energy Management And Auditing | 3 | 59 | 5.1% |
| EET201 Circuits And Networks | 0 | 72 | 0.0% |
| EET202 Dc Machines And Transformers | 0 | 90 | 0.0% |
| EET203 Measurements And Instrumentation | 0 | 32 | 0.0% |
| EET204 Electromagnetic Theory | 1 | 69 | 1.4% |
| EET205 Analog Electronics | 0 | 62 | 0.0% |
| EET206 Digital Electronics | 0 | 79 | 0.0% |
| EET301 Power Systems I | 0 | 70 | 0.0% |
| EET302 Linear Control Systems | 1 | 59 | 1.7% |
| EET303 Microprocessors And Microcontrollers | 0 | 77 | 0.0% |
| EET304 Power Systems Ii | 0 | 63 | 0.0% |
| EET305 Signals And Systems | 0 | 23 | 0.0% |
| EET306 Power Electronics | 0 | 58 | 0.0% |
| EET307 Synchronous And Induction Machine | 0 | 48 | 0.0% |
| EET312 Biomedical Instrumentation | 1 | 38 | 2.6% |
| EET322 Renewable Energy Systems | 0 | 22 | 0.0% |
| EET401 Advanced Control Systems | 2 | 92 | 2.2% |
| EET402 Electrical System Design And Estimation | 2 | 38 | 5.3% |
| EET413 Electric Drives | 2 | 42 | 4.8% |
| EET418 Electric And Hybrid Vehicles | 0 | 21 | 0.0% |
| EET418042502 Electric And Hybrid Vehicles | 1 | 18 | 5.6% |
| EET424 Energy Management | 2 | 43 | 4.7% |
| EET425 Energy Management | 1 | 24 | 4.2% |
| EET426 Special Electric Machines | 2 | 30 | 6.7% |
| EET463 Illumination Technology | 3 | 64 | 4.7% |
| EST200 Design & Engineering | 903 | 861 | 104.9% |
| GAEST305 Digital Electronics And Logic Design | 1 | 8 | 12.5% |
| GAMAT301 Mathematics For Information Science-3 | 0 | 9 | 0.0% |
| GNEST305 Introduction To Artificial Intelligence And Data Science | 1 | 8 | 12.5% |
| GYMAT301 Mathematics For Electrical Science And Physical Science-3 | 1 | 6 | 16.7% |
| HS200 Business Economics | 1040 | 1050 | 99.0% |
| HS210 Life Skills | 0 | 96 | 0.0% |
| HS300 Principles Of Management | 12 | 630 | 1.9% |
| HUT200 Professional Ethics | 7 | 602 | 1.2% |
| HUT300 Industrial Economics & Foreign Trade | 4 | 324 | 1.2% |
| HUT310 Management For Engineers | 9 | 204 | 4.4% |
| IE306 Supply Chain And Logistics Management | 0 | 47 | 0.0% |
| MA201 Linear Algebra And Complex Analysis | 6 | 432 | 1.4% |
| MA202 Probability Distributions | 931 | 889 | 104.7% |
| MA204 Probability | 476 | 460 | 103.5% |
| MA205 Probability | 0 | 13 | 0.0% |
| MAT201 Partial Differential Equations And Complex Analysis | 0 | 112 | 0.0% |
| MAT202 Probability | 3 | 234 | 1.3% |
| MAT203 Discrete Mathematical Structures | 0 | 124 | 0.0% |
| MAT204 Probability | 4 | 356 | 1.1% |
| MAT206 Graph Theory | 232 | 312 | 74.4% |
| MAT236 Mathematics For Artificial Intelligence | 3 | 57 | 5.3% |
| MAT256 Probability And Statistical Modelling | 292 | 238 | 122.7% |
| MAT266 Mathematical Foundations For Security Systems | 0 | 3 | 0.0% |
| MCN201 Sustainable Engineering | 0 | 276 | 0.0% |
| MCN202 Constitution Of India | 3 | 192 | 1.6% |
| MCN301 Disaster Management | 0 | 48 | 0.0% |
| MCN401 Industrial Safety Engineering | 1 | 72 | 1.4% |
| ME200 Fluid Mechanics And Machinery | 268 | 248 | 108.1% |
| ME201 Mechanics Of Solids(Me | 1 | 83 | 1.2% |
| ME202 Advanced Mechanics Of Solids | 2 | 82 | 2.4% |
| ME203 Mechanics Of Fluids | 0 | 91 | 0.0% |
| ME204 Thermal Engineering | 1 | 105 | 1.0% |
| ME205 Thermodynamics | 0 | 77 | 0.0% |
| ME206 Fluid Machinery(Me) | 140 | 127 | 110.2% |
| ME210 Metallurgy And Materials Engineering | 10 | 216 | 4.6% |
| ME211 Mechanics Of Solids And Mechanics Of Machines | 0 | 7 | 0.0% |
| ME220 Manufacturing Technology | 240 | 230 | 104.3% |
| ME301 Mechanics Of Machinery | 0 | 120 | 0.0% |
| ME302 Heat And Mass Transfer | 0 | 66 | 0.0% |
| ME303 Machine Tools And Signal Manufacturing | 0 | 85 | 0.0% |
| ME304 Dynamics Of Machinery | 1 | 75 | 1.3% |
| ME305 Computer Programming & Numerical Methods | 1 | 41 | 2.4% |
| ME306 Advanced Manufacturing Technology | 2 | 32 | 6.2% |
| ME308 Computer Aided Design And Analysis | 2 | 80 | 2.5% |
| ME312 Metrology And Instrumentation | 0 | 83 | 0.0% |
| ME366 Advanced Metal Joining Technology | 0 | 30 | 0.0% |
| ME367 Non-Destructive Testing | 2 | 70 | 2.9% |
| ME369 Tribology | 1 | 49 | 2.0% |
| ME376 Maintenance Engineering | 0 | 25 | 0.0% |
| ME401 Design Of Machine Elements-I | 1 | 74 | 1.4% |
| ME402 Design Of Machine Elements-Ii | 0 | 63 | 0.0% |
| ME403 Advanced Energy Engineering | 1 | 18 | 5.6% |
| ME404 Industrial Engineering | 0 | 99 | 0.0% |
| ME405 Refrigeration And Air Conditioning | 142 | 136 | 104.4% |
| ME407 Mechatronics | 0 | 32 | 0.0% |
| ME409 Compressible Fluid Flow | 1 | 89 | 1.1% |
| ME463 Automobile Engineering | 0 | 83 | 0.0% |
| ME467 Cryogenic Engineering | 0 | 8 | 0.0% |
| ME476 Material Handling & Facilities Planning | 0 | 72 | 0.0% |
| MET201 Mechanics Of Solids | 0 | 57 | 0.0% |
| MET202 Engineering Thermodynamics | 1 | 67 | 1.5% |
| MET203 Mechanics Of Fluids | 0 | 32 | 0.0% |
| MET204 Manufacturing Process | 2 | 85 | 2.4% |
| MET205 Metallurgy And Material Science | 0 | 73 | 0.0% |
| MET206 Fluid Machinery | 0 | 64 | 0.0% |
| MET301 Mechanics Of Machinery | 0 | 74 | 0.0% |
| MET302 Heat And Mass Transfer | 0 | 54 | 0.0% |
| MET303 Thermal Engineering | 0 | 78 | 0.0% |
| MET304 Dynamics And Design Of Machinery | 1 | 62 | 1.6% |
| MET305 Industrial & Systems Engineering | 0 | 22 | 0.0% |
| MET306 Advanced Manufacturing Engineering | 2 | 48 | 4.2% |
| MET307 Machine Tools And Metrology | 3 | 46 | 6.5% |
| MET312 Non Destructive Testing | 1 | 57 | 1.8% |
| MET352 Automobile Engineering | 0 | 23 | 0.0% |
| MET372 Advanced Metal Joining Techniques | 1 | 82 | 1.2% |
| MET401 Design Of Machine Elements | 1 | 62 | 1.6% |
| MET402 Mechatronics | 0 | 74 | 0.0% |
| MET413 Advanced Methods In Nondestructive Testing | 1 | 73 | 1.4% |
| MET414 Quality Management | 0 | 40 | 0.0% |
| MET416 Composite Materials | 0 | 18 | 0.0% |
| MET445 Renewable Energy Engineering | 2 | 98 | 2.0% |
| MET463 Operations Management | 2 | 73 | 2.7% |
| MET464 Micro And Nano Manufacturing | 0 | 22 | 0.0% |
| MET466 Technology Management | 0 | 21 | 0.0% |
| MET468 Additive Manufacturing | 0 | 25 | 0.0% |
| MET478 Power Plant Engineering | 0 | 22 | 0.0% |
| MP469 Industrial Psychology And Organizational Behaviour | 6 | 228 | 2.6% |
| MR201 C Programming | 0 | 65 | 0.0% |
| MR202 Sensors And Actuators(Mc) | 1 | 74 | 1.4% |
| MR205 Science Of Measurement | 11 | 87 | 12.6% |
| MR301 Linear Control Systems | 3 | 50 | 6.0% |
| MR303 Microprocessor And Microcontrollers | 2 | 54 | 3.7% |
| MR304 Digital Image Processing And Machine Vision | 1 | 31 | 3.2% |
| MR305 Plc And Data Acquisition Systems | 0 | 42 | 0.0% |
| MR306 Mechanics Of Solids | 0 | 35 | 0.0% |
| MR307 Thermodynamics | 0 | 52 | 0.0% |
| MR308 Digital Manufacturing | 0 | 5 | 0.0% |
| MR363 Object Oriented Programming | 1 | 68 | 1.5% |
| MR401 Advanced Automation Systems | 2 | 44 | 4.5% |
| MR402 Soft Computing Techniques | 2 | 56 | 3.6% |
| MR403 Nanotechnology | 2 | 65 | 3.1% |
| MR404 Power Electronics And Drives | 2 | 37 | 5.4% |
| MR405 Embedded Systems | 1 | 31 | 3.2% |
| MR407 Autotronics | 1 | 16 | 6.2% |
| MR409 Micro Electro Mechanical Systems | 1 | 15 | 6.7% |
| MR465 Entrepreneurship | 1 | 46 | 2.2% |
| MR468 Research Methodology | 1 | 23 | 4.3% |
| MR469 Industrial Psychology And Organisational Behaviour | 0 | 14 | 0.0% |
| MRT201 Electrical Machines & Drives | 0 | 58 | 0.0% |
| MRT202 Thermodynamics | 1 | 79 | 1.3% |
| MRT203 Analog And Digital Electronics | 0 | 39 | 0.0% |
| MRT204 Sensors And Actuators | 0 | 73 | 0.0% |
| MRT205 Mechanics Of Solids | 0 | 65 | 0.0% |
| MRT206 Microprocessor And Embedded Systems | 2 | 96 | 2.1% |
| MRT301 Introduction To Robotics | 0 | 25 | 0.0% |
| MRT302 Robotics & Automation | 0 | 39 | 0.0% |
| MRT303 Linear Control Systems | 1 | 73 | 1.4% |
| MRT304 Digital Image Processing & Machine Vision | 1 | 64 | 1.6% |
| MRT305 Plc & Data Acquisition Systems | 0 | 21 | 0.0% |
| MRT306 Industrial Hydraulics & Pneumatics | 1 | 57 | 1.8% |
| MRT307 Soft Computing Techniques | 0 | 23 | 0.0% |
| MRT322 Biomedical Instrumentation | 0 | 20 | 0.0% |
| MRT342 Automobile Engineering | 0 | 19 | 0.0% |
| MRT401 Advanced Automation Systems | 1 | 35 | 2.9% |
| MRT402 Autotronics | 0 | 27 | 0.0% |
| MRT433 Renewable Energy | 0 | 36 | 0.0% |
| MRT453 Entrepreneurship | 0 | 7 | 0.0% |
| PBADT304 Introduction To Data Science | 0 | 9 | 0.0% |
| PBCCT304 Basic Concepts In Computer Networks | 0 | 7 | 0.0% |
| PBCET304 Surveying & Geomatics | 0 | 7 | 0.0% |
| PBCST304 Object Oriented Programming | 0 | 8 | 0.0% |
| PBECT304 Logic Circuit Design | 0 | 7 | 0.0% |
| PBEET304 Analog Electronics | 0 | 7 | 0.0% |
| PCAIT302 Foundations Of Artificial Intelligence | 0 | 8 | 0.0% |
| PCCET302 Fluid Mechanics | 1 | 10 | 10.0% |
| PCCET303 Structural Analysis-1 | 1 | 8 | 12.5% |
| PCCST302 Theory Of Computation | 0 | 8 | 0.0% |
| PCCST303 Data Structures And Algorithms | 0 | 7 | 0.0% |
| PCECT302 Solid State Devices | 0 | 7 | 0.0% |
| PCECT303 Analog Circuits | 1 | 9 | 11.1% |
| PCEET302 Circuits & Networks | 0 | 11 | 0.0% |
| PCEET303 Dc Machines & Transformers | 1 | 10 | 10.0% |
| RAT201 Processing And Properties Of Materials | 0 | 69 | 0.0% |
| RAT202 Kinematics And Dynamics Of Mechanisms | 0 | 64 | 0.0% |
| RAT203 Electronic Devices And Circuits | 0 | 39 | 0.0% |
| RAT204 Manufacturing Processes | 0 | 14 | 0.0% |
| RAT205 Digital Electronics | 0 | 56 | 0.0% |
| RAT206 Microcontrollers And Embedded Systems | 1 | 86 | 1.2% |
| RAT301 Introduction To Robotics | 0 | 31 | 0.0% |
| RAT302 Design Of Machine Elements | 0 | 40 | 0.0% |
| RAT303 Solid Mechanics | 0 | 80 | 0.0% |
| RAT304 Electric Drives And Control | 1 | 41 | 2.4% |
| RAT305 Industrial Automation | 0 | 25 | 0.0% |
| RAT306 Signals And Systems | 0 | 35 | 0.0% |
| RAT307 Control Systems | 0 | 33 | 0.0% |
| RAT312 Sensors And Transducers | 1 | 21 | 4.8% |
| RAT342 Mechanical Measurements And Metrology | 0 | 15 | 0.0% |
| RAT401 Algorithms And Data Structures | 0 | 51 | 0.0% |
| RAT402 Ai And Machine Learning | 0 | 8 | 0.0% |
| RAT418 Mechatronic System Design | 0 | 13 | 0.0% |
| RAT423 Plc And Distributed Control Systems | 1 | 12 | 8.3% |
| UCHUT346 Economics For Engineers | 1 | 6 | 16.7% |
| UCHUT347 Engineering Ethics And Sustainable Development | 0 | 7 | 0.0% |

## Paper coverage

| Paper | Answered | Eligible | Coverage |
|---|---|---|---|
| ADT301 · June 2024 (Supplementary) | 0 | 25 | 0.0% |
| ADT301 · June 2026 (Supplementary) | 0 | 27 | 0.0% |
| ADT301 · May 2025 (Supplementary) | 0 | 27 | 0.0% |
| ADT302 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| ADT402 · August 2024 (Supplementary) | 0 | 9 | 0.0% |
| ADT402 · September 2026 (Supplementary) | 0 | 22 | 0.0% |
| ADT453 · April 2025 (Supplementary) | 0 | 23 | 0.0% |
| AIT304 · December 2025 (Supplementary) | 0 | 27 | 0.0% |
| AIT304 · January 2024 (Supplementary) | 0 | 25 | 0.0% |
| AIT307 · June 2024 (Supplementary) | 0 | 29 | 0.0% |
| AIT307 · June 2026 (Supplementary) | 1 | 16 | 6.2% |
| AIT307 · May 2025 (Supplementary) | 0 | 28 | 0.0% |
| AIT322 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| AIT322 · January 2024 (Supplementary) | 1 | 24 | 4.2% |
| AIT362 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| AIT362 · January 2024 (Supplementary) | 0 | 24 | 0.0% |
| AIT401 · April 2025 (Supplementary) | 1 | 22 | 4.5% |
| AIT401 · May 2026 (Supplementary) | 0 | 23 | 0.0% |
| AMT305 · June 2024 (Supplementary) | 0 | 52 | 0.0% |
| AMT305 · June 2026 (Supplementary) | 0 | 46 | 0.0% |
| AMT416 · September 2026 (Supplementary) | 0 | 25 | 0.0% |
| BT362 · June 2023 (Supplementary) | 0 | 12 | 0.0% |
| BT362 · May 2023 (Supplementary) | 6 | 42 | 14.3% |
| BT362 · May 2024 (Supplementary) | 0 | 60 | 0.0% |
| BT362 · October 2019 (Supplementary) | 0 | 90 | 0.0% |
| BT362 · October 2022 (Supplementary) | 0 | 12 | 0.0% |
| CCT305 · June 2026 (Supplementary) | 0 | 22 | 0.0% |
| CCT307 · June 2026 (Supplementary) | 1 | 16 | 6.2% |
| CE201 · April 2018 (Supplementary) | 0 | 14 | 0.0% |
| CE201 · December 2020 (Supplementary) | 0 | 12 | 0.0% |
| CE201 · December 2022 (Supplementary) | 0 | 16 | 0.0% |
| CE201 · December 2023 (Supplementary) | 0 | 7 | 0.0% |
| CE201 · January 2022 (Supplementary) | 0 | 15 | 0.0% |
| CE201 · June 2024 (Supplementary) | 0 | 16 | 0.0% |
| CE201 · May 2019 (Supplementary) | 0 | 7 | 0.0% |
| CE201 · September 2020 (Supplementary) | 0 | 24 | 0.0% |
| CE202 · August 2021 (Supplementary) | 0 | 11 | 0.0% |
| CE202 · December 2018 (Supplementary) | 0 | 17 | 0.0% |
| CE202 · December 2019 (Supplementary) | 0 | 9 | 0.0% |
| CE202 · June 2022 (Supplementary) | 0 | 13 | 0.0% |
| CE202 · May 2023 (Supplementary) | 0 | 8 | 0.0% |
| CE202 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| CE203 · April 2018 (Supplementary) | 13 | 12 | 108.3% |
| CE203 · December 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE203 · December 2022 (Supplementary) | 8 | 8 | 100.0% |
| CE203 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE203 · January 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE203 · June 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE203 · May 2019 (Supplementary) | 25 | 23 | 108.7% |
| CE203 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CE204 · August 2021 (Supplementary) | 0 | 7 | 0.0% |
| CE204 · December 2018 (Supplementary) | 0 | 10 | 0.0% |
| CE204 · December 2019 (Supplementary) | 0 | 11 | 0.0% |
| CE204 · June 2022 (Supplementary) | 0 | 12 | 0.0% |
| CE204 · September 2020 (Supplementary) | 0 | 2 | 0.0% |
| CE205 · April 2018 (Supplementary) | 0 | 1 | 0.0% |
| CE205 · December 2020 (Supplementary) | 0 | 19 | 0.0% |
| CE205 · December 2022 (Supplementary) | 0 | 15 | 0.0% |
| CE205 · December 2023 (Supplementary) | 1 | 6 | 16.7% |
| CE205 · January 2022 (Supplementary) | 1 | 14 | 7.1% |
| CE205 · June 2024 (Supplementary) | 0 | 3 | 0.0% |
| CE205 · May 2019 (Supplementary) | 0 | 7 | 0.0% |
| CE205 · September 2020 (Supplementary) | 0 | 6 | 0.0% |
| CE206 · August 2021 (Supplementary) | 32 | 30 | 106.7% |
| CE206 · December 2018 (Supplementary) | 15 | 15 | 100.0% |
| CE206 · December 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE206 · January 2024 (Supplementary) | 26 | 25 | 104.0% |
| CE206 · June 2022 (Supplementary) | 19 | 18 | 105.6% |
| CE206 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| CE206 · September 2020 (Supplementary) | 22 | 21 | 104.8% |
| CE207 · April 2018 (Supplementary) | 0 | 6 | 0.0% |
| CE207 · December 2020 (Supplementary) | 0 | 17 | 0.0% |
| CE207 · December 2022 (Supplementary) | 0 | 16 | 0.0% |
| CE207 · December 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE207 · January 2022 (Supplementary) | 0 | 14 | 0.0% |
| CE207 · June 2024 (Supplementary) | 0 | 12 | 0.0% |
| CE207 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| CE207 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| CE208 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| CE208 · December 2018 (Supplementary) | 13 | 13 | 100.0% |
| CE208 · December 2019 (Supplementary) | 11 | 8 | 137.5% |
| CE208 · January 2024 (Supplementary) | 9 | 9 | 100.0% |
| CE208 · Lune 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE208 · May 2023 (Supplementary) | 26 | 23 | 113.0% |
| CE208 · September 2020 (Supplementary) | 39 | 35 | 111.4% |
| CE301 · April 2018 (Supplementary) | 0 | 12 | 0.0% |
| CE301 · December 2023 (Supplementary) | 0 | 17 | 0.0% |
| CE301 · January 2022 (Supplementary) | 0 | 17 | 0.0% |
| CE301 · January 2023 (Supplementary) | 0 | 15 | 0.0% |
| CE301 · June 2024 (Supplementary) | 0 | 5 | 0.0% |
| CE301 · September 2020 (Supplementary) | 0 | 13 | 0.0% |
| CE302 · December 2019 (Supplementary) | 0 | 17 | 0.0% |
| CE302 · January 2024 (Supplementary) | 0 | 17 | 0.0% |
| CE302 · May 2022 (Supplementary) | 0 | 14 | 0.0% |
| CE302 · May 2023 (Supplementary) | 0 | 13 | 0.0% |
| CE302 · May 2024 (Supplementary) | 0 | 11 | 0.0% |
| CE302 · September 2020 (Supplementary) | 0 | 14 | 0.0% |
| CE303 · April 2018 (Supplementary) | 0 | 16 | 0.0% |
| CE303 · December 2023 (Supplementary) | 0 | 8 | 0.0% |
| CE303 · January 2023 (Supplementary) | 0 | 5 | 0.0% |
| CE303 · June 2024 (Supplementary) | 0 | 6 | 0.0% |
| CE303 · May 2019 (Supplementary) | 0 | 6 | 0.0% |
| CE303 · September 2020 (Supplementary) | 0 | 4 | 0.0% |
| CE304 · January 2024 (Supplementary) | 0 | 2 | 0.0% |
| CE304 · May 2022 (Supplementary) | 0 | 14 | 0.0% |
| CE304 · May 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE304 · May 2024 (Supplementary) | 0 | 5 | 0.0% |
| CE304 · September 2020 (Supplementary) | 0 | 5 | 0.0% |
| CE305 · April 2018 (Supplementary) | 0 | 24 | 0.0% |
| CE305 · December 2023 (Supplementary) | 0 | 22 | 0.0% |
| CE305 · January 2022 (Supplementary) | 0 | 9 | 0.0% |
| CE305 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE305 · June 2024 (Supplementary) | 0 | 13 | 0.0% |
| CE305 · May 2019 (Supplementary) | 0 | 13 | 0.0% |
| CE305 · September 2020 (Supplementary) | 0 | 21 | 0.0% |
| CE306 · December 2019 (Supplementary) | 0 | 7 | 0.0% |
| CE306 · January 2024 (Supplementary) | 0 | 13 | 0.0% |
| CE306 · May 2022 (Supplementary) | 1 | 12 | 8.3% |
| CE306 · May 2023 (Supplementary) | 0 | 12 | 0.0% |
| CE306 · May 2024 (Supplementary) | 1 | 14 | 7.1% |
| CE306 · September 2020 (Supplementary) | 1 | 13 | 7.7% |
| CE307 · April 2018 (Supplementary) | 1 | 11 | 9.1% |
| CE307 · December 2023 (Supplementary) | 0 | 6 | 0.0% |
| CE307 · January 2022 (Supplementary) | 0 | 7 | 0.0% |
| CE307 · January 2023 (Supplementary) | 0 | 14 | 0.0% |
| CE307 · June 2024 (Supplementary) | 0 | 9 | 0.0% |
| CE307 · May 2019 (Supplementary) | 1 | 8 | 12.5% |
| CE307 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| CE308 · December 2019 (Supplementary) | 0 | 6 | 0.0% |
| CE308 · January 2024 (Supplementary) | 0 | 22 | 0.0% |
| CE308 · May 2022 (Supplementary) | 0 | 8 | 0.0% |
| CE308 · May 2023 (Supplementary) | 0 | 3 | 0.0% |
| CE308 · May 2024 (Supplementary) | 0 | 18 | 0.0% |
| CE308 · September 2020 (Supplementary) | 0 | 17 | 0.0% |
| CE309 · April 2018 (Supplementary) | 0 | 4 | 0.0% |
| CE309 · December 2023 (Supplementary) | 0 | 12 | 0.0% |
| CE309 · January 2022 (Supplementary) | 0 | 11 | 0.0% |
| CE309 · January 2023 (Supplementary) | 1 | 23 | 4.3% |
| CE309 · May 2019 (Supplementary) | 0 | 24 | 0.0% |
| CE309 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| CE361 · January 2022 (Supplementary) | 0 | 5 | 0.0% |
| CE361 · September 2020 (Supplementary) | 1 | 6 | 16.7% |
| CE362 · December 2019 (Supplementary) | 0 | 12 | 0.0% |
| CE362 · January 2024 (Supplementary) | 0 | 4 | 0.0% |
| CE362 · May 2022 (Supplementary) | 0 | 5 | 0.0% |
| CE362 · May 2023 (Supplementary) | 0 | 7 | 0.0% |
| CE362 · September 2020 (Supplementary) | 0 | 4 | 0.0% |
| CE365 · December 2023 (Supplementary) | 0 | 5 | 0.0% |
| CE365 · January 2022 (Supplementary) | 0 | 5 | 0.0% |
| CE365 · January 2023 (Supplementary) | 0 | 5 | 0.0% |
| CE365 · June 2024 (Supplementary) | 0 | 13 | 0.0% |
| CE365 · September 2020 (Supplementary) | 0 | 5 | 0.0% |
| CE366 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| CE366 · May 2022 (Supplementary) | 0 | 8 | 0.0% |
| CE366 · May 2023 (Supplementary) | 0 | 12 | 0.0% |
| CE366 · May 2024 (Supplementary) | 0 | 14 | 0.0% |
| CE371 · January 2022 (Supplementary) | 0 | 7 | 0.0% |
| CE371 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE371 · May 2019 (Supplementary) | 1 | 9 | 11.1% |
| CE371 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| CE401 · August 2021 (Supplementary) | 0 | 13 | 0.0% |
| CE401 · December 2023 (Supplementary) | 0 | 7 | 0.0% |
| CE401 · January 2023 (Supplementary) | 0 | 19 | 0.0% |
| CE401 · June 2022 (Supplementary) | 0 | 18 | 0.0% |
| CE401 · May 2019 (Supplementary) | 0 | 12 | 0.0% |
| CE401 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| CE401 · Sept 2020 (Supplementary) | 0 | 15 | 0.0% |
| CE402 · August 2021 (Supplementary) | 0 | 12 | 0.0% |
| CE402 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| CE402 · June 2023 (Supplementary) | 1 | 13 | 7.7% |
| CE402 · May 2024 (Supplementary) | 0 | 10 | 0.0% |
| CE402 · October 2019 (Supplementary) | 0 | 7 | 0.0% |
| CE402 · October 2022 (Supplementary) | 0 | 19 | 0.0% |
| CE403 · August 2021 (Supplementary) | 0 | 10 | 0.0% |
| CE403 · December 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE403 · January 2023 (Supplementary) | 0 | 16 | 0.0% |
| CE403 · June 2022 (Supplementary) | 0 | 4 | 0.0% |
| CE403 · June 2024 (Supplementary) | 0 | 2 | 0.0% |
| CE403 · May 2019 (Supplementary) | 0 | 10 | 0.0% |
| CE403 · September 2020 (Supplementary) | 0 | 6 | 0.0% |
| CE404 · August 2021 (Supplementary) | 1 | 6 | 16.7% |
| CE404 · January 2024 (Supplementary) | 1 | 10 | 10.0% |
| CE404 · June 2023 (Supplementary) | 0 | 11 | 0.0% |
| CE404 · May 2024 (Supplementary) | 1 | 16 | 6.2% |
| CE404 · October 2019 (Supplementary) | 1 | 9 | 11.1% |
| CE404 · October 2022 (Supplementary) | 0 | 9 | 0.0% |
| CE405 · August 2021 (Supplementary) | 0 | 15 | 0.0% |
| CE405 · December 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE405 · January 2023 (Supplementary) | 0 | 3 | 0.0% |
| CE405 · June 2022 (Supplementary) | 0 | 2 | 0.0% |
| CE405 · May 2019 (Supplementary) | 1 | 19 | 5.3% |
| CE405 · May 2024 (Supplementary) | 0 | 6 | 0.0% |
| CE405 · September 2020 (Supplementary) | 0 | 7 | 0.0% |
| CE407 · August 2021 (Supplementary) | 0 | 24 | 0.0% |
| CE407 · December 2023 (Supplementary) | 1 | 10 | 10.0% |
| CE407 · January 2023 (Supplementary) | 0 | 11 | 0.0% |
| CE407 · June 2022 (Supplementary) | 0 | 5 | 0.0% |
| CE407 · May 2019 (Supplementary) | 1 | 17 | 5.9% |
| CE407 · May 2024 (Supplementary) | 0 | 9 | 0.0% |
| CE407 · September 2020 (Supplementary) | 0 | 11 | 0.0% |
| CE409 · December 2023 (Supplementary) | 0 | 10 | 0.0% |
| CE409 · January 2023 (Supplementary) | 0 | 6 | 0.0% |
| CE409 · June 2022 (Supplementary) | 0 | 14 | 0.0% |
| CE409 · May 2019 (Supplementary) | 0 | 14 | 0.0% |
| CE409 · May 2024 (Supplementary) | 0 | 10 | 0.0% |
| CE409 · September 2020 (Supplementary) | 1 | 15 | 6.7% |
| CE465 · August 2021 (Supplementary) | 0 | 12 | 0.0% |
| CE465 · December 2023 (Supplementary) | 0 | 11 | 0.0% |
| CE465 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE465 · June 2022 (Supplementary) | 0 | 12 | 0.0% |
| CE469 · December 2023 (Supplementary) | 0 | 9 | 0.0% |
| CE469 · January 2023 (Supplementary) | 0 | 8 | 0.0% |
| CE469 · June 2022 (Supplementary) | 0 | 10 | 0.0% |
| CE469 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| CE473 · May 2019 (Supplementary) | 1 | 5 | 20.0% |
| CE473 · September 2020 (Supplementary) | 0 | 15 | 0.0% |
| CE474 · August 2021 (Supplementary) | 0 | 12 | 0.0% |
| CE474 · June 2023 (Supplementary) | 0 | 12 | 0.0% |
| CE474 · October 2019 (Supplementary) | 0 | 5 | 0.0% |
| CE474 · October 2022 (Supplementary) | 0 | 5 | 0.0% |
| CE482 · June 2023 (Supplementary) | 0 | 60 | 0.0% |
| CE482 · May 2024 (Supplementary) | 0 | 60 | 0.0% |
| CE482 · October 2022 (Supplementary) | 0 | 45 | 0.0% |
| CE488 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| CE488 · June 2023 (Supplementary) | 0 | 18 | 0.0% |
| CE488 · May 2024 (Supplementary) | 0 | 13 | 0.0% |
| CE488 · October 2022 (Supplementary) | 0 | 16 | 0.0% |
| CE488 · September 2020 (Supplementary) | 0 | 16 | 0.0% |
| CET201 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| CET201 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| CET201 · June 2026 (Supplementary) | 0 | 31 | 0.0% |
| CET202 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| CET202 · January 2024 (Supplementary) | 0 | 20 | 0.0% |
| CET202 · June 2023 (Supplementary) | 0 | 20 | 0.0% |
| CET202 · May 2026 (Supplementary) | 0 | 24 | 0.0% |
| CET203 · December 2025 (Supplementary) | 0 | 14 | 0.0% |
| CET203 · June 2026 (Supplementary) | 0 | 29 | 0.0% |
| CET204 · December 2025 (Supplementary) | 0 | 25 | 0.0% |
| CET204 · January 2024 (Supplementary) | 0 | 14 | 0.0% |
| CET204 · June 2023 (Supplementary) | 0 | 13 | 0.0% |
| CET204 · May 2026 (Supplementary) | 0 | 2 | 0.0% |
| CET205 · December 2023 (Supplementary) | 0 | 19 | 0.0% |
| CET205 · December 2025 (Supplementary) | 0 | 16 | 0.0% |
| CET205 · June 2026 (Supplementary) | 0 | 16 | 0.0% |
| CET206 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| CET206 · January 2024 (Supplementary) | 0 | 5 | 0.0% |
| CET206 · June 2023 (Supplementary) | 0 | 27 | 0.0% |
| CET206 · May 2026 (Supplementary) | 0 | 16 | 0.0% |
| CET301 · June 2024 (Supplementary) | 0 | 19 | 0.0% |
| CET301 · June 2026 (Supplementary) | 0 | 24 | 0.0% |
| CET301 · May 2025 (Supplementary) | 1 | 10 | 10.0% |
| CET302 · December 2025 (Supplementary) | 0 | 16 | 0.0% |
| CET302 · January 2024 (Supplementary) | 1 | 10 | 10.0% |
| CET302 · May 2023 (Supplementary) | 0 | 9 | 0.0% |
| CET303 · June 2024 (Supplementary) | 0 | 23 | 0.0% |
| CET303 · June 2026 (Supplementary) | 0 | 26 | 0.0% |
| CET303 · May 2025 (Supplementary) | 1 | 28 | 3.6% |
| CET304 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| CET304 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| CET304 · May 2023 (Supplementary) | 0 | 21 | 0.0% |
| CET305 · June 2024 (Supplementary) | 0 | 28 | 0.0% |
| CET305 · June 2026 (Supplementary) | 0 | 29 | 0.0% |
| CET306 · December 2025 (Supplementary) | 0 | 13 | 0.0% |
| CET306 · January 2024 (Supplementary) | 0 | 12 | 0.0% |
| CET306 · May 2023 (Supplementary) | 0 | 16 | 0.0% |
| CET307 · June 2024 (Supplementary) | 0 | 20 | 0.0% |
| CET307 · June 2026 (Supplementary) | 0 | 10 | 0.0% |
| CET307 · May 2025 (Supplementary) | 0 | 26 | 0.0% |
| CET309 · June 2024 (Supplementary) | 0 | 22 | 0.0% |
| CET309 · June 2026 (Supplementary) | 0 | 2 | 0.0% |
| CET352 · May 2023 (Supplementary) | 1 | 22 | 4.5% |
| CET362 · May 2023 (Supplementary) | 1 | 17 | 5.9% |
| CET401 · April 2025 (Supplementary) | 0 | 12 | 0.0% |
| CET401 · May 2023 (Supplementary) | 0 | 11 | 0.0% |
| CET401 · May 2024 (Supplementary) | 1 | 13 | 7.7% |
| CET401 · May 2026 (Supplementary) | 0 | 22 | 0.0% |
| CET402 · August 2024 (Supplementary) | 0 | 14 | 0.0% |
| CET402 · October 2023 (Supplementary) | 1 | 18 | 5.6% |
| CET402 · September 2025 (Supplementary) | 0 | 5 | 0.0% |
| CET402 · September 2026 (Supplementary) | 0 | 16 | 0.0% |
| CET415 · April 2025 (Supplementary) | 0 | 22 | 0.0% |
| CET415 · May 2023 (Supplementary) | 0 | 11 | 0.0% |
| CET415 · May 2024 (Supplementary) | 1 | 20 | 5.0% |
| CET415 · May 2026 (Supplementary) | 0 | 22 | 0.0% |
| CET423 · April 2025 (Supplementary) | 0 | 14 | 0.0% |
| CET423 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| CET423 · May 2024 (Supplementary) | 0 | 27 | 0.0% |
| CET423 · May 2026 (Supplementary) | 0 | 21 | 0.0% |
| CET445 · April 2025 (Supplementary) | 1 | 13 | 7.7% |
| CET445 · May 2023 (Supplementary) | 0 | 9 | 0.0% |
| CET445 · May 2024 (Supplementary) | 0 | 11 | 0.0% |
| CET453 · May 2026 (Supplementary) | 0 | 21 | 0.0% |
| CET456 · October 2023 (Supplementary) | 0 | 23 | 0.0% |
| CET456 · September 2025 (Supplementary) | 0 | 12 | 0.0% |
| CET456 · September 2026 (Supplementary) | 0 | 16 | 0.0% |
| CET458 · October 2023 (Supplementary) | 1 | 22 | 4.5% |
| CET458 · September 2025 (Supplementary) | 0 | 15 | 0.0% |
| CET458 · September 2026 (Supplementary) | 0 | 14 | 0.0% |
| CET464 · August 2024 (Supplementary) | 0 | 17 | 0.0% |
| CET464 · October 2023 (Supplementary) | 1 | 9 | 11.1% |
| CET464 · September 2025 (Supplementary) | 0 | 6 | 0.0% |
| CET464 · September 2026 (Supplementary) | 0 | 19 | 0.0% |
| CET468 · August 2024 (Supplementary) | 0 | 17 | 0.0% |
| CH307 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| CS201 · April 2018 (Supplementary) | 31 | 31 | 100.0% |
| CS201 · December 2020 (Supplementary) | 27 | 26 | 103.8% |
| CS201 · December 2023 (Supplementary) | 17 | 15 | 113.3% |
| CS201 · Decembet 2022 (Supplementary) | 12 | 10 | 120.0% |
| CS201 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| CS201 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CS201 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS201 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| CS202 · August 2021 (Supplementary) | 0 | 11 | 0.0% |
| CS202 · December 2018 (Supplementary) | 0 | 4 | 0.0% |
| CS202 · December 2019 (Supplementary) | 0 | 4 | 0.0% |
| CS202 · January 2024 (Supplementary) | 0 | 12 | 0.0% |
| CS202 · June 2022 (Supplementary) | 0 | 18 | 0.0% |
| CS202 · May 2023 (Supplementary) | 0 | 5 | 0.0% |
| CS202 · May 2024 (Supplementary) | 0 | 19 | 0.0% |
| CS202 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| CS203 · April 2018 (Supplementary) | 0 | 23 | 0.0% |
| CS203 · December 2022 (Supplementary) | 0 | 9 | 0.0% |
| CS203 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| CS203 · Decembet 2020 (Supplementary) | 0 | 19 | 0.0% |
| CS203 · January 2022 (Supplementary) | 1 | 4 | 25.0% |
| CS203 · June 2024 (Supplementary) | 0 | 11 | 0.0% |
| CS203 · May 2019 (Supplementary) | 1 | 12 | 8.3% |
| CS203 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| CS204 · August 2021 (Supplementary) | 16 | 15 | 106.7% |
| CS204 · December 2018 (Supplementary) | 23 | 23 | 100.0% |
| CS204 · December 2019 (Supplementary) | 21 | 21 | 100.0% |
| CS204 · January 2024 (Supplementary) | 21 | 17 | 123.5% |
| CS204 · June 2022 (Supplementary) | 11 | 11 | 100.0% |
| CS204 · May 2023 (Supplementary) | 20 | 20 | 100.0% |
| CS204 · May 2024 (Supplementary) | 10 | 9 | 111.1% |
| CS204 · September 2020 (Supplementary) | 17 | 17 | 100.0% |
| CS205 · April 2018 (Supplementary) | 18 | 18 | 100.0% |
| CS205 · December 2020 (Supplementary) | 18 | 17 | 105.9% |
| CS205 · December 2022 (Supplementary) | 14 | 13 | 107.7% |
| CS205 · December 2023 (Supplementary) | 19 | 18 | 105.6% |
| CS205 · January 2022 (Supplementary) | 18 | 16 | 112.5% |
| CS205 · June 2024 (Supplementary) | 20 | 19 | 105.3% |
| CS205 · May 2019 (Supplementary) | 18 | 17 | 105.9% |
| CS205 · September 2020 (Supplementary) | 26 | 25 | 104.0% |
| CS206 · August 2021 (Supplementary) | 20 | 19 | 105.3% |
| CS206 · December 2018 (Supplementary) | 9 | 7 | 128.6% |
| CS206 · December 2019 (Supplementary) | 34 | 30 | 113.3% |
| CS206 · January 2024 (Supplementary) | 4 | 4 | 100.0% |
| CS206 · June 2022 (Supplementary) | 4 | 4 | 100.0% |
| CS206 · May 2023 (Supplementary) | 25 | 21 | 119.0% |
| CS206 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS206 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| CS207 · April 2018 (Supplementary) | 1 | 3 | 33.3% |
| CS207 · December 2020 (Supplementary) | 1 | 25 | 4.0% |
| CS207 · December 2022 (Supplementary) | 0 | 13 | 0.0% |
| CS207 · December 2023 (Supplementary) | 1 | 13 | 7.7% |
| CS207 · June 2024 (Supplementary) | 1 | 17 | 5.9% |
| CS207 · May 2019 (Supplementary) | 0 | 19 | 0.0% |
| CS207 · September 2020 (Supplementary) | 1 | 18 | 5.6% |
| CS208 · August 2021 (Supplementary) | 32 | 32 | 100.0% |
| CS208 · December 2018 (Supplementary) | 27 | 26 | 103.8% |
| CS208 · December 2019 (Supplementary) | 15 | 12 | 125.0% |
| CS208 · January 2024 (Supplementary) | 23 | 21 | 109.5% |
| CS208 · June 2022 (Supplementary) | 19 | 18 | 105.6% |
| CS208 · May 2023 (Supplementary) | 32 | 26 | 123.1% |
| CS208 · May 2024 (Supplementary) | 9 | 7 | 128.6% |
| CS208 · September 2020 (Supplementary) | 17 | 15 | 113.3% |
| CS301 · April 2018 (Supplementary) | 0 | 14 | 0.0% |
| CS301 · December 2023 (Supplementary) | 0 | 4 | 0.0% |
| CS301 · January 2022 (Supplementary) | 0 | 3 | 0.0% |
| CS301 · January 2023 (Supplementary) | 2 | 17 | 11.8% |
| CS301 · June 2024 (Supplementary) | 1 | 2 | 50.0% |
| CS301 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| CS302 · December 2019 (Supplementary) | 0 | 13 | 0.0% |
| CS302 · January 2024 (Supplementary) | 0 | 24 | 0.0% |
| CS302 · May 2022 (Supplementary) | 0 | 17 | 0.0% |
| CS302 · May 2023 (Supplementary) | 0 | 14 | 0.0% |
| CS302 · May 2024 (Supplementary) | 0 | 5 | 0.0% |
| CS302 · September 2020 (Supplementary) | 1 | 2 | 50.0% |
| CS303 · April 2018 (Supplementary) | 0 | 17 | 0.0% |
| CS303 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| CS303 · January 2023 (Supplementary) | 1 | 19 | 5.3% |
| CS303 · June 2024 (Supplementary) | 0 | 15 | 0.0% |
| CS303 · May 2019 (Supplementary) | 1 | 6 | 16.7% |
| CS303 · September 2020 (Supplementary) | 0 | 22 | 0.0% |
| CS304 · December 2019 (Supplementary) | 0 | 3 | 0.0% |
| CS304 · January 2024 (Supplementary) | 0 | 19 | 0.0% |
| CS304 · May 2022 (Supplementary) | 1 | 17 | 5.9% |
| CS304 · May 2023 (Supplementary) | 0 | 22 | 0.0% |
| CS304 · May 2024 (Supplementary) | 0 | 18 | 0.0% |
| CS304 · September 2020 (Supplementary) | 1 | 18 | 5.6% |
| CS305 · April 2018 (Supplementary) | 0 | 10 | 0.0% |
| CS305 · December 2023 (Supplementary) | 0 | 6 | 0.0% |
| CS305 · January 2022 (Supplementary) | 1 | 12 | 8.3% |
| CS305 · January 2023 (Supplementary) | 1 | 14 | 7.1% |
| CS305 · June 2024 (Supplementary) | 0 | 4 | 0.0% |
| CS305 · May 2019 (Supplementary) | 1 | 18 | 5.6% |
| CS305 · September 2020 (Supplementary) | 1 | 14 | 7.1% |
| CS306 · December 2019 (Supplementary) | 0 | 15 | 0.0% |
| CS306 · January 2024 (Supplementary) | 0 | 25 | 0.0% |
| CS306 · May 2022 (Supplementary) | 0 | 13 | 0.0% |
| CS306 · May 2023 (Supplementary) | 1 | 13 | 7.7% |
| CS306 · May 2024 (Supplementary) | 0 | 23 | 0.0% |
| CS306 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| CS307 · April 2018 (Supplementary) | 27 | 26 | 103.8% |
| CS307 · December 2023 (Supplementary) | 22 | 21 | 104.8% |
| CS307 · January 2022 (Supplementary) | 17 | 16 | 106.2% |
| CS307 · January 2023 (Supplementary) | 11 | 11 | 100.0% |
| CS307 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| CS307 · May 2019 (Supplementary) | 17 | 16 | 106.2% |
| CS307 · September 2020 (Supplementary) | 18 | 17 | 105.9% |
| CS308 · December 2019 (Supplementary) | 0 | 16 | 0.0% |
| CS308 · January 2024 (Supplementary) | 1 | 21 | 4.8% |
| CS308 · May 2022 (Supplementary) | 0 | 5 | 0.0% |
| CS308 · May 2023 (Supplementary) | 0 | 15 | 0.0% |
| CS308 · May 2024 (Supplementary) | 0 | 14 | 0.0% |
| CS308 · September 2020 (Supplementary) | 0 | 29 | 0.0% |
| CS309 · April 2018 (Supplementary) | 0 | 2 | 0.0% |
| CS309 · December 2023 (Supplementary) | 0 | 12 | 0.0% |
| CS309 · January 2022 (Supplementary) | 0 | 11 | 0.0% |
| CS309 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| CS309 · May 2019 (Supplementary) | 1 | 14 | 7.1% |
| CS309 · September 2020 (Supplementary) | 0 | 7 | 0.0% |
| CS352 · May 2022 (Supplementary) | 0 | 28 | 0.0% |
| CS361 · April 2018 (Supplementary) | 16 | 15 | 106.7% |
| CS361 · December 2023 (Supplementary) | 24 | 21 | 114.3% |
| CS361 · January 2022 (Supplementary) | 12 | 11 | 109.1% |
| CS361 · January 2023 (Supplementary) | 17 | 17 | 100.0% |
| CS361 · June 2024 (Supplementary) | 15 | 15 | 100.0% |
| CS361 · May 2019 (Supplementary) | 21 | 20 | 105.0% |
| CS361 · September 2020 (Supplementary) | 16 | 13 | 123.1% |
| CS364 · December 2019 (Supplementary) | 0 | 9 | 0.0% |
| CS364 · January 2024 (Supplementary) | 0 | 14 | 0.0% |
| CS364 · May 2022 (Supplementary) | 1 | 6 | 16.7% |
| CS364 · May 2023 (Supplementary) | 0 | 5 | 0.0% |
| CS364 · September 2020 (Supplementary) | 0 | 14 | 0.0% |
| CS365 · January 2022 (Supplementary) | 0 | 13 | 0.0% |
| CS365 · May 2019 (Supplementary) | 1 | 16 | 6.2% |
| CS366 · January 2024 (Supplementary) | 1 | 16 | 6.2% |
| CS366 · May 2022 (Supplementary) | 0 | 23 | 0.0% |
| CS367 · April 2018 (Supplementary) | 0 | 22 | 0.0% |
| CS367 · January 2022 (Supplementary) | 0 | 1 | 0.0% |
| CS367 · January 2023 (Supplementary) | 2 | 17 | 11.8% |
| CS367 · May 2019 (Supplementary) | 0 | 15 | 0.0% |
| CS367 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| CS368 · December 2019 (Supplementary) | 1 | 20 | 5.0% |
| CS368 · January 2024 (Supplementary) | 0 | 11 | 0.0% |
| CS368 · May 2022 (Supplementary) | 0 | 20 | 0.0% |
| CS368 · May 2023 (Supplementary) | 0 | 22 | 0.0% |
| CS368 · May 2024 (Supplementary) | 0 | 3 | 0.0% |
| CS368 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| CS401 · December 2023 (Supplementary) | 19 | 16 | 118.8% |
| CS401 · January 2023 (Supplementary) | 25 | 21 | 119.0% |
| CS401 · June 2022 (Supplementary) | 22 | 18 | 122.2% |
| CS401 · May 2019 (Supplementary) | 29 | 27 | 107.4% |
| CS401 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| CS401 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| CS402 · August 2021 (Supplementary) | 17 | 15 | 113.3% |
| CS402 · January 2024 (Supplementary) | 25 | 23 | 108.7% |
| CS402 · June 2023 (Supplementary) | 24 | 24 | 100.0% |
| CS402 · May 2024 (Supplementary) | 25 | 23 | 108.7% |
| CS402 · October 2019 (Supplementary) | 11 | 9 | 122.2% |
| CS402 · October 2022 (Supplementary) | 12 | 11 | 109.1% |
| CS402 · September 2020 (Supplementary) | 32 | 25 | 128.0% |
| CS403 · August 2021 (Supplementary) | 11 | 10 | 110.0% |
| CS403 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| CS403 · January 2023 (Supplementary) | 27 | 26 | 103.8% |
| CS403 · June 2022 (Supplementary) | 19 | 16 | 118.8% |
| CS403 · June 2024 (Supplementary) | 27 | 24 | 112.5% |
| CS403 · May 2019 (Supplementary) | 22 | 17 | 129.4% |
| CS403 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
| CS404 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| CS404 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| CS404 · June 2023 (Supplementary) | 20 | 16 | 125.0% |
| CS404 · May 2024 (Supplementary) | 24 | 24 | 100.0% |
| CS404 · October 2019 (Supplementary) | 23 | 20 | 115.0% |
| CS404 · October 2022 (Supplementary) | 28 | 24 | 116.7% |
| CS404 · September 2020 (Supplementary) | 18 | 16 | 112.5% |
| CS405 · August 2021 (Supplementary) | 28 | 27 | 103.7% |
| CS405 · December 2023 (Supplementary) | 13 | 11 | 118.2% |
| CS405 · January 2023 (Supplementary) | 16 | 14 | 114.3% |
| CS405 · June 2024 (Supplementary) | 28 | 26 | 107.7% |
| CS405 · Lune 2022 (Supplementary) | 23 | 21 | 109.5% |
| CS405 · May 2019 (Supplementary) | 22 | 21 | 104.8% |
| CS405 · September 2020 (Supplementary) | 18 | 16 | 112.5% |
| CS407 · August 2021 (Supplementary) | 23 | 20 | 115.0% |
| CS407 · December 2023 (Supplementary) | 15 | 13 | 115.4% |
| CS407 · January 2023 (Supplementary) | 28 | 25 | 112.0% |
| CS407 · June 2022 (Supplementary) | 12 | 10 | 120.0% |
| CS407 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| CS407 · May 2024 (Supplementary) | 27 | 23 | 117.4% |
| CS407 · September 2020 (Supplementary) | 27 | 25 | 108.0% |
| CS409 · December 2023 (Supplementary) | 17 | 16 | 106.2% |
| CS409 · January 2023 (Supplementary) | 20 | 19 | 105.3% |
| CS409 · June 2022 (Supplementary) | 22 | 21 | 104.8% |
| CS409 · May 2019 (Supplementary) | 27 | 25 | 108.0% |
| CS409 · May 2024 (Supplementary) | 21 | 20 | 105.0% |
| CS409 · September 2020 (Supplementary) | 21 | 18 | 116.7% |
| CS463 · August 2021 (Supplementary) | 0 | 19 | 0.0% |
| CS463 · September 2020 (Supplementary) | 0 | 20 | 0.0% |
| CS465 · August 2021 (Supplementary) | 0 | 9 | 0.0% |
| CS465 · December 2023 (Supplementary) | 1 | 27 | 3.7% |
| CS465 · January 2023 (Supplementary) | 0 | 10 | 0.0% |
| CS465 · June 2022 (Supplementary) | 1 | 14 | 7.1% |
| CS465 · May 2019 (Supplementary) | 1 | 19 | 5.3% |
| CS465 · May 2024 (Supplementary) | 0 | 19 | 0.0% |
| CS465 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| CS467 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| CS467 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| CS467 · June 2022 (Supplementary) | 0 | 9 | 0.0% |
| CS467 · May 2019 (Supplementary) | 1 | 28 | 3.6% |
| CS467 · May 2024 (Supplementary) | 1 | 18 | 5.6% |
| CS467 · September 2020 (Supplementary) | 0 | 20 | 0.0% |
| CS468 · August 2021 (Supplementary) | 1 | 19 | 5.3% |
| CS468 · October 2019 (Supplementary) | 0 | 20 | 0.0% |
| CS468 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| CS472 · January 2024 (Supplementary) | 20 | 17 | 117.6% |
| CS472 · June 2023 (Supplementary) | 23 | 21 | 109.5% |
| CS472 · May 2024 (Supplementary) | 18 | 13 | 138.5% |
| CS472 · October 2019 (Supplementary) | 25 | 21 | 119.0% |
| CS472 · October 2022 (Supplementary) | 29 | 26 | 111.5% |
| CS472 · September 2020 (Supplementary) | 28 | 23 | 121.7% |
| CST201 · December 2023 (Supplementary) | 0 | 4 | 0.0% |
| CST201 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| CST201 · June 2026 (Supplementary) | 0 | 26 | 0.0% |
| CST201 · May 2025 (Supplementary) | 0 | 36 | 0.0% |
| CST202 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST202 · January 2026 (Supplementary) | 20 | 20 | 100.0% |
| CST202 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| CST202 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| CST203 · December 2025 (Supplementary) | 0 | 14 | 0.0% |
| CST203 · June 2026 (Supplementary) | 0 | 3 | 0.0% |
| CST204 · December 2025 (Supplementary) | 0 | 9 | 0.0% |
| CST204 · January 2024 (Supplementary) | 0 | 21 | 0.0% |
| CST204 · June 2023 (Supplementary) | 0 | 26 | 0.0% |
| CST204 · May 2026 (Supplementary) | 0 | 2 | 0.0% |
| CST205 · December 2023 (Supplementary) | 0 | 5 | 0.0% |
| CST205 · December 2025 (Supplementary) | 0 | 23 | 0.0% |
| CST205 · June 2026 (Supplementary) | 0 | 4 | 0.0% |
| CST206 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST206 · January 2026 (Supplementary) | 22 | 22 | 100.0% |
| CST206 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| CST301 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST301 · June 2026 (Supplementary) | 12 | 10 | 120.0% |
| CST301 · May 2025 (Supplementary) | 22 | 22 | 100.0% |
| CST302 · December 2025 (Supplementary) | 0 | 20 | 0.0% |
| CST302 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| CST302 · May 2023 (Supplementary) | 5 | 24 | 20.8% |
| CST303 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| CST303 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| CST303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST304 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| CST304 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| CST304 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| CST305 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CST305 · June 2026 (Supplementary) | 9 | 9 | 100.0% |
| CST306 · December 2025 (Supplementary) | 0 | 2 | 0.0% |
| CST306 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| CST306 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| CST307 · June 2024 (Supplementary) | 4 | 11 | 36.4% |
| CST307 · June 2026 (Supplementary) | 5 | 10 | 50.0% |
| CST307 · May 2025 (Supplementary) | 26 | 30 | 86.7% |
| CST309 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST309 · June 2026 (Supplementary) | 23 | 22 | 104.5% |
| CST362 · December 2025 (Supplementary) | 0 | 33 | 0.0% |
| CST362 · January 2024 (Supplementary) | 0 | 31 | 0.0% |
| CST362 · May 2023 (Supplementary) | 1 | 28 | 3.6% |
| CST401 · May 2023 (Supplementary) | 0 | 22 | 0.0% |
| CST401 · May 2024 (Supplementary) | 0 | 17 | 0.0% |
| CST401 · May 2026 (Supplementary) | 0 | 13 | 0.0% |
| CST402 · August 2024 (Supplementary) | 18 | 17 | 105.9% |
| CST402 · October 2023 (Supplementary) | 12 | 12 | 100.0% |
| CST402 · September 2025 (Supplementary) | 29 | 28 | 103.6% |
| CST402 · September 2026 (Supplementary) | 8 | 8 | 100.0% |
| CST413 · May 2023 (Supplementary) | 0 | 46 | 0.0% |
| CST413 · May 2024 (Supplementary) | 0 | 2 | 0.0% |
| CST423 · April 2025 (Supplementary) | 0 | 23 | 0.0% |
| CST423 · May 2024 (Supplementary) | 1 | 29 | 3.4% |
| CST428 · September 2025 (Supplementary) | 0 | 10 | 0.0% |
| CST428 · September 2026 (Supplementary) | 0 | 21 | 0.0% |
| CST433 · May 2023 (Supplementary) | 0 | 11 | 0.0% |
| CST433 · May 2024 (Supplementary) | 1 | 24 | 4.2% |
| CST438 · August 2024 (Supplementary) | 1 | 24 | 4.2% |
| CST438 · October 2023 (Supplementary) | 1 | 20 | 5.0% |
| CST444 · August 2024 (Supplementary) | 0 | 20 | 0.0% |
| CST444 · September 2026 (Supplementary) | 0 | 23 | 0.0% |
| CST454 · August 2024 (Supplementary) | 0 | 46 | 0.0% |
| CST458 · August 2024 (Supplementary) | 2 | 38 | 5.3% |
| CST463 · April 2025 (Supplementary) | 0 | 24 | 0.0% |
| CST463 · May 2024 (Supplementary) | 1 | 24 | 4.2% |
| CST463 · May 2026 (Supplementary) | 0 | 19 | 0.0% |
| CST464 · August 2024 (Supplementary) | 1 | 15 | 6.7% |
| CST464 · October 2023 (Supplementary) | 0 | 26 | 0.0% |
| CST466 · October 2023 (Supplementary) | 0 | 12 | 0.0% |
| CST466 · September 2026 (Supplementary) | 0 | 24 | 0.0% |
| CST473 · April 2025 (Supplementary) | 1 | 21 | 4.8% |
| CST473 · May 2026 (Supplementary) | 0 | 25 | 0.0% |
| CST476 · October 2023 (Supplementary) | 0 | 46 | 0.0% |
| EC201 · April 2018 (Supplementary) | 0 | 15 | 0.0% |
| EC201 · December 2020 (Supplementary) | 0 | 6 | 0.0% |
| EC201 · December 2022 (Supplementary) | 0 | 10 | 0.0% |
| EC201 · December 2023 (Supplementary) | 0 | 15 | 0.0% |
| EC201 · January 2022 (Supplementary) | 0 | 9 | 0.0% |
| EC201 · June 2024 (Supplementary) | 1 | 10 | 10.0% |
| EC201 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| EC201 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| EC202 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC202 · December 2018 (Supplementary) | 6 | 6 | 100.0% |
| EC202 · January 2024 (Supplementary) | 22 | 21 | 104.8% |
| EC202 · June 2022 (Supplementary) | 25 | 25 | 100.0% |
| EC202 · May 2023 (Supplementary) | 12 | 11 | 109.1% |
| EC202 · May 2024 (Supplementary) | 21 | 20 | 105.0% |
| EC202 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| EC203 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| EC203 · December 2020 (Supplementary) | 17 | 17 | 100.0% |
| EC203 · December 2022 (Supplementary) | 17 | 16 | 106.2% |
| EC203 · December 2023 (Supplementary) | 14 | 13 | 107.7% |
| EC203 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| EC203 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| EC203 · May 2019 (Supplementary) | 11 | 9 | 122.2% |
| EC203 · September 2020 (Supplementary) | 24 | 23 | 104.3% |
| EC204 · August 2021 (Supplementary) | 0 | 14 | 0.0% |
| EC204 · December 2018 (Supplementary) | 0 | 6 | 0.0% |
| EC204 · December 2019 (Supplementary) | 0 | 20 | 0.0% |
| EC204 · January 2024 (Supplementary) | 0 | 6 | 0.0% |
| EC204 · June 2022 (Supplementary) | 0 | 10 | 0.0% |
| EC204 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| EC204 · May 2024 (Supplementary) | 0 | 3 | 0.0% |
| EC204 · September 2020 (Supplementary) | 1 | 4 | 25.0% |
| EC205 · December 2020 (Supplementary) | 1 | 10 | 10.0% |
| EC205 · December 2022 (Supplementary) | 0 | 11 | 0.0% |
| EC205 · January 2022 (Supplementary) | 0 | 14 | 0.0% |
| EC205 · June 2024 (Supplementary) | 1 | 7 | 14.3% |
| EC205 · May 2019 (Supplementary) | 0 | 19 | 0.0% |
| EC205 · September 2020 (Supplementary) | 0 | 4 | 0.0% |
| EC206 · August 2021 (Supplementary) | 0 | 17 | 0.0% |
| EC206 · December 2018 (Supplementary) | 0 | 10 | 0.0% |
| EC206 · December 2019 (Supplementary) | 0 | 4 | 0.0% |
| EC206 · January 2024 (Supplementary) | 0 | 6 | 0.0% |
| EC206 · June 2022 (Supplementary) | 0 | 19 | 0.0% |
| EC206 · May 2023 (Supplementary) | 0 | 19 | 0.0% |
| EC206 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| EC207 · April 2018 (Supplementary) | 0 | 12 | 0.0% |
| EC207 · December 2020 (Supplementary) | 0 | 2 | 0.0% |
| EC207 · December 2022 (Supplementary) | 0 | 13 | 0.0% |
| EC207 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| EC207 · January 2022 (Supplementary) | 0 | 5 | 0.0% |
| EC207 · June 2024 (Supplementary) | 0 | 12 | 0.0% |
| EC207 · May 2019 (Supplementary) | 1 | 16 | 6.2% |
| EC207 · September 2020 (Supplementary) | 0 | 20 | 0.0% |
| EC208 · August 2021 (Supplementary) | 0 | 17 | 0.0% |
| EC208 · December 2018 (Supplementary) | 0 | 2 | 0.0% |
| EC208 · December 2019 (Supplementary) | 0 | 13 | 0.0% |
| EC208 · January 2024 (Supplementary) | 0 | 8 | 0.0% |
| EC208 · June 2022 (Supplementary) | 0 | 9 | 0.0% |
| EC208 · May 2023 (Supplementary) | 0 | 13 | 0.0% |
| EC208 · September 2020 (Supplementary) | 1 | 16 | 6.2% |
| EC209 · December 2022 (Supplementary) | 0 | 20 | 0.0% |
| EC209 · December 2023 (Supplementary) | 0 | 38 | 0.0% |
| EC209 · Decembet 2020 (Supplementary) | 0 | 30 | 0.0% |
| EC209 · January 2022 (Supplementary) | 2 | 36 | 5.6% |
| EC209 · June 2024 (Supplementary) | 0 | 34 | 0.0% |
| EC209 · May 2019 (Supplementary) | 2 | 32 | 6.2% |
| EC209 · September 2020 (Supplementary) | 2 | 28 | 7.1% |
| EC212 · August 2021 (Supplementary) | 2 | 12 | 16.7% |
| EC212 · December 2019 (Supplementary) | 0 | 30 | 0.0% |
| EC212 · January 2024 (Supplementary) | 0 | 24 | 0.0% |
| EC212 · June 2022 (Supplementary) | 0 | 22 | 0.0% |
| EC212 · May 2023 (Supplementary) | 0 | 14 | 0.0% |
| EC212 · May 2024 (Supplementary) | 0 | 16 | 0.0% |
| EC212 · September 2020 (Supplementary) | 0 | 16 | 0.0% |
| EC301 · April 2018 (Supplementary) | 0 | 16 | 0.0% |
| EC301 · December 2023 (Supplementary) | 0 | 14 | 0.0% |
| EC301 · January 2022 (Supplementary) | 0 | 15 | 0.0% |
| EC301 · January 2023 (Supplementary) | 0 | 8 | 0.0% |
| EC301 · September 2020 (Supplementary) | 0 | 13 | 0.0% |
| EC302 · December 2019 (Supplementary) | 0 | 15 | 0.0% |
| EC302 · January 2024 (Supplementary) | 0 | 21 | 0.0% |
| EC302 · May 2022 (Supplementary) | 0 | 9 | 0.0% |
| EC302 · May 2023 (Supplementary) | 0 | 14 | 0.0% |
| EC302 · May 2024 (Supplementary) | 0 | 8 | 0.0% |
| EC302 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EC303 · April 2018 (Supplementary) | 0 | 12 | 0.0% |
| EC303 · December 2023 (Supplementary) | 0 | 11 | 0.0% |
| EC303 · January 2023 (Supplementary) | 0 | 18 | 0.0% |
| EC303 · June 2024 (Supplementary) | 0 | 10 | 0.0% |
| EC303 · May 2019 (Supplementary) | 0 | 10 | 0.0% |
| EC303 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EC304 · December 2019 (Supplementary) | 0 | 4 | 0.0% |
| EC304 · January 2024 (Supplementary) | 0 | 17 | 0.0% |
| EC304 · May 2022 (Supplementary) | 0 | 6 | 0.0% |
| EC304 · May 2023 (Supplementary) | 0 | 11 | 0.0% |
| EC304 · May 2024 (Supplementary) | 0 | 12 | 0.0% |
| EC304 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EC305 · April 2018 (Supplementary) | 0 | 21 | 0.0% |
| EC305 · December 2023 (Supplementary) | 0 | 2 | 0.0% |
| EC305 · January 2022 (Supplementary) | 0 | 15 | 0.0% |
| EC305 · January 2023 (Supplementary) | 0 | 17 | 0.0% |
| EC305 · June 2024 (Supplementary) | 0 | 9 | 0.0% |
| EC305 · May 2019 (Supplementary) | 0 | 5 | 0.0% |
| EC305 · September 2020 (Supplementary) | 0 | 17 | 0.0% |
| EC306 · December 2019 (Supplementary) | 0 | 2 | 0.0% |
| EC306 · January 2024 (Supplementary) | 0 | 20 | 0.0% |
| EC306 · May 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC306 · May 2023 (Supplementary) | 0 | 10 | 0.0% |
| EC306 · May 2024 (Supplementary) | 0 | 15 | 0.0% |
| EC306 · September 2020 (Supplementary) | 1 | 3 | 33.3% |
| EC307 · April 2018 (Supplementary) | 0 | 18 | 0.0% |
| EC307 · December 2023 (Supplementary) | 0 | 14 | 0.0% |
| EC307 · January 2022 (Supplementary) | 1 | 14 | 7.1% |
| EC307 · January 2023 (Supplementary) | 0 | 13 | 0.0% |
| EC307 · June 2024 (Supplementary) | 0 | 10 | 0.0% |
| EC307 · May 2019 (Supplementary) | 1 | 12 | 8.3% |
| EC307 · September 2020 (Supplementary) | 0 | 14 | 0.0% |
| EC308 · December 2019 (Supplementary) | 0 | 17 | 0.0% |
| EC308 · January 2024 (Supplementary) | 0 | 19 | 0.0% |
| EC308 · May 2022 (Supplementary) | 0 | 10 | 0.0% |
| EC308 · May 2023 (Supplementary) | 0 | 5 | 0.0% |
| EC308 · May 2024 (Supplementary) | 0 | 15 | 0.0% |
| EC308 · September 2020 (Supplementary) | 0 | 16 | 0.0% |
| EC312 · December 2019 (Supplementary) | 0 | 14 | 0.0% |
| EC312 · January 2024 (Supplementary) | 0 | 11 | 0.0% |
| EC312 · May 2022 (Supplementary) | 0 | 18 | 0.0% |
| EC312 · May 2023 (Supplementary) | 1 | 20 | 5.0% |
| EC312 · May 2024 (Supplementary) | 0 | 13 | 0.0% |
| EC312 · September 2020 (Supplementary) | 0 | 20 | 0.0% |
| EC360 · January 2022 (Supplementary) | 0 | 24 | 0.0% |
| EC361 · September 2020 (Supplementary) | 0 | 15 | 0.0% |
| EC363 · December 2023 (Supplementary) | 0 | 12 | 0.0% |
| EC363 · January 2022 (Supplementary) | 0 | 12 | 0.0% |
| EC363 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| EC363 · June 2024 (Supplementary) | 0 | 18 | 0.0% |
| EC363 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EC365 · April 2018 (Supplementary) | 0 | 9 | 0.0% |
| EC365 · December 2023 (Supplementary) | 0 | 6 | 0.0% |
| EC365 · January 2022 (Supplementary) | 0 | 13 | 0.0% |
| EC365 · January 2023 (Supplementary) | 0 | 13 | 0.0% |
| EC365 · June 2024 (Supplementary) | 0 | 7 | 0.0% |
| EC365 · May 2019 (Supplementary) | 0 | 10 | 0.0% |
| EC365 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| EC368 · December 2019 (Supplementary) | 0 | 15 | 0.0% |
| EC368 · May 2022 (Supplementary) | 0 | 13 | 0.0% |
| EC368 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| EC370 · December 2019 (Supplementary) | 1 | 11 | 9.1% |
| EC370 · January 2023 (Supplementary) | 0 | 24 | 0.0% |
| EC370 · January 2024 (Supplementary) | 0 | 12 | 0.0% |
| EC370 · May 2022 (Supplementary) | 0 | 9 | 0.0% |
| EC370 · May 2023 (Supplementary) | 0 | 19 | 0.0% |
| EC370 · May 2024 (Supplementary) | 0 | 14 | 0.0% |
| EC370 · September 2020 (Supplementary) | 0 | 19 | 0.0% |
| EC401 · August 2021 (Supplementary) | 20 | 17 | 117.6% |
| EC401 · December 2023 (Supplementary) | 19 | 19 | 100.0% |
| EC401 · January 2022 (Supplementary) | 25 | 25 | 100.0% |
| EC401 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC401 · May 2019 (Supplementary) | 25 | 25 | 100.0% |
| EC401 · May 2024 (Supplementary) | 17 | 15 | 113.3% |
| EC401 · Sept 2020 (Supplementary) | 24 | 23 | 104.3% |
| EC402 · August 2021 (Supplementary) | 0 | 4 | 0.0% |
| EC402 · January 2024 (Supplementary) | 1 | 11 | 9.1% |
| EC402 · June 2023 (Supplementary) | 0 | 6 | 0.0% |
| EC402 · October 2019 (Supplementary) | 0 | 15 | 0.0% |
| EC402 · October 2022 (Supplementary) | 0 | 8 | 0.0% |
| EC402 · September 2020 (Supplementary) | 1 | 6 | 16.7% |
| EC403 · August 2021 (Supplementary) | 0 | 18 | 0.0% |
| EC403 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| EC403 · June 2022 (Supplementary) | 0 | 24 | 0.0% |
| EC403 · June 2024 (Supplementary) | 0 | 12 | 0.0% |
| EC403 · May 2019 (Supplementary) | 0 | 23 | 0.0% |
| EC403 · September 2020 (Supplementary) | 0 | 11 | 0.0% |
| EC404 · August 2021 (Supplementary) | 0 | 14 | 0.0% |
| EC404 · January 2024 (Supplementary) | 0 | 11 | 0.0% |
| EC404 · June 2023 (Supplementary) | 0 | 11 | 0.0% |
| EC404 · October 2019 (Supplementary) | 0 | 3 | 0.0% |
| EC404 · October 2022 (Supplementary) | 0 | 17 | 0.0% |
| EC404 · September 2020 (Supplementary) | 0 | 6 | 0.0% |
| EC405 · August 2021 (Supplementary) | 0 | 15 | 0.0% |
| EC405 · December 2023 (Supplementary) | 0 | 17 | 0.0% |
| EC405 · January 2023 (Supplementary) | 0 | 21 | 0.0% |
| EC405 · June 2024 (Supplementary) | 1 | 13 | 7.7% |
| EC405 · Lune 2022 (Supplementary) | 1 | 5 | 20.0% |
| EC405 · May 2019 (Supplementary) | 0 | 16 | 0.0% |
| EC405 · September 2020 (Supplementary) | 0 | 3 | 0.0% |
| EC407 · August 2021 (Supplementary) | 0 | 14 | 0.0% |
| EC407 · December 2023 (Supplementary) | 0 | 7 | 0.0% |
| EC407 · January 2023 (Supplementary) | 1 | 8 | 12.5% |
| EC407 · June 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC407 · May 2019 (Supplementary) | 0 | 11 | 0.0% |
| EC407 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| EC407 · September 2020 (Supplementary) | 1 | 1 | 100.0% |
| EC409 · December 2023 (Supplementary) | 0 | 7 | 0.0% |
| EC409 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| EC409 · June 2022 (Supplementary) | 0 | 8 | 0.0% |
| EC409 · May 2019 (Supplementary) | 0 | 10 | 0.0% |
| EC409 · May 2024 (Supplementary) | 0 | 12 | 0.0% |
| EC409 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| EC461 · August 2021 (Supplementary) | 0 | 18 | 0.0% |
| EC461 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| EC462 · October 2019 (Supplementary) | 0 | 14 | 0.0% |
| EC462 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| EC468 · January 2024 (Supplementary) | 0 | 15 | 0.0% |
| EC468 · June 2023 (Supplementary) | 0 | 7 | 0.0% |
| EC468 · October 2019 (Supplementary) | 0 | 15 | 0.0% |
| EC468 · October 2022 (Supplementary) | 0 | 17 | 0.0% |
| EC469 · August 2021 (Supplementary) | 1 | 4 | 25.0% |
| EC469 · December 2023 (Supplementary) | 0 | 14 | 0.0% |
| EC469 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| EC469 · June 2022 (Supplementary) | 0 | 12 | 0.0% |
| EC469 · May 2019 (Supplementary) | 0 | 11 | 0.0% |
| EC469 · May 2024 (Supplementary) | 0 | 15 | 0.0% |
| EC469 · September 2020 (Supplementary) | 0 | 4 | 0.0% |
| EC482 · September 2020 (Supplementary) | 0 | 30 | 0.0% |
| ECT201 · December 2023 (Supplementary) | 0 | 28 | 0.0% |
| ECT201 · December 2025 (Supplementary) | 0 | 40 | 0.0% |
| ECT201 · June 2026 (Supplementary) | 0 | 28 | 0.0% |
| ECT202 · January 2024 (Supplementary) | 1 | 19 | 5.3% |
| ECT202 · January 2026 (Supplementary) | 0 | 22 | 0.0% |
| ECT202 · June 2023 (Supplementary) | 0 | 8 | 0.0% |
| ECT202 · May 2026 (Supplementary) | 0 | 29 | 0.0% |
| ECT203 · December 2025 (Supplementary) | 0 | 70 | 0.0% |
| ECT203 · June 2026 (Supplementary) | 0 | 32 | 0.0% |
| ECT204 · December 2025 (Supplementary) | 0 | 26 | 0.0% |
| ECT204 · January 2024 (Supplementary) | 0 | 12 | 0.0% |
| ECT204 · June 2023 (Supplementary) | 0 | 22 | 0.0% |
| ECT204 · May 2026 (Supplementary) | 0 | 9 | 0.0% |
| ECT205 · December 2023 (Supplementary) | 0 | 42 | 0.0% |
| ECT205 · December 2025 (Supplementary) | 0 | 54 | 0.0% |
| ECT206 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| ECT206 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| ECT206 · June 2023 (Supplementary) | 1 | 21 | 4.8% |
| ECT206 · May 2026 (Supplementary) | 1 | 29 | 3.4% |
| ECT301 · June 2024 (Supplementary) | 0 | 24 | 0.0% |
| ECT301 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| ECT301 · May 2025 (Supplementary) | 0 | 27 | 0.0% |
| ECT302 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| ECT302 · January 2024 (Supplementary) | 0 | 26 | 0.0% |
| ECT302 · May 2023 (Supplementary) | 0 | 27 | 0.0% |
| ECT303 · June 2024 (Supplementary) | 0 | 25 | 0.0% |
| ECT303 · June 2026 (Supplementary) | 0 | 31 | 0.0% |
| ECT303 · May 2025 (Supplementary) | 0 | 30 | 0.0% |
| ECT304 · December 2025 (Supplementary) | 0 | 20 | 0.0% |
| ECT304 · January 2024 (Supplementary) | 0 | 25 | 0.0% |
| ECT304 · May 2023 (Supplementary) | 0 | 28 | 0.0% |
| ECT305 · June 2026 (Supplementary) | 0 | 40 | 0.0% |
| ECT306 · December 2025 (Supplementary) | 0 | 25 | 0.0% |
| ECT306 · January 2024 (Supplementary) | 0 | 25 | 0.0% |
| ECT306 · May 2023 (Supplementary) | 0 | 28 | 0.0% |
| ECT307 · June 2026 (Supplementary) | 0 | 19 | 0.0% |
| ECT307 · May 2025 (Supplementary) | 0 | 23 | 0.0% |
| ECT312 · Decembe 1202 (Supplementary) | 0 | 13 | 0.0% |
| ECT322 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| ECT322 · January 2024 (Supplementary) | 0 | 22 | 0.0% |
| ECT322 · May 2023 (Supplementary) | 0 | 13 | 0.0% |
| ECT352 · December 2025 (Supplementary) | 0 | 20 | 0.0% |
| ECT352 · January 2024 (Supplementary) | 1 | 22 | 4.5% |
| ECT352 · May 2023 (Supplementary) | 1 | 18 | 5.6% |
| ECT401 · April 2025 (Supplementary) | 0 | 25 | 0.0% |
| ECT401 · May 2024 (Supplementary) | 1 | 25 | 4.0% |
| ECT401 · May 2026 (Supplementary) | 0 | 16 | 0.0% |
| ECT402 · August 2024 (Supplementary) | 1 | 25 | 4.0% |
| ECT402 · October 2023 (Supplementary) | 0 | 17 | 0.0% |
| ECT402 · September 2026 (Supplementary) | 0 | 23 | 0.0% |
| ECT413 · May 2024 (Supplementary) | 1 | 15 | 6.7% |
| ECT414 · August 2024 (Supplementary) | 0 | 21 | 0.0% |
| ECT414 · September 2026 (Supplementary) | 0 | 22 | 0.0% |
| ECT434 · October 2023 (Supplementary) | 1 | 20 | 5.0% |
| ECT443 · April 2025 (Supplementary) | 1 | 22 | 4.5% |
| ECT443 · May 2026 (Supplementary) | 0 | 25 | 0.0% |
| ECT456 · October 2023 (Supplementary) | 0 | 21 | 0.0% |
| ECT456 · September 2025 (Supplementary) | 0 | 4 | 0.0% |
| ECT456 · September 2026 (Supplementary) | 0 | 18 | 0.0% |
| ECT468 · August 2024 (Supplementary) | 0 | 20 | 0.0% |
| ECT468 · September 2026 (Supplementary) | 0 | 21 | 0.0% |
| EE201 · April 2018 (Supplementary) | 1 | 8 | 12.5% |
| EE201 · December 2020 (Supplementary) | 0 | 8 | 0.0% |
| EE201 · December 2022 (Supplementary) | 0 | 2 | 0.0% |
| EE201 · December 2023 (Supplementary) | 1 | 11 | 9.1% |
| EE201 · January 2022 (Supplementary) | 1 | 14 | 7.1% |
| EE201 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| EE201 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| EE202 · August 2021 (Supplementary) | 0 | 21 | 0.0% |
| EE202 · December 2018 (Supplementary) | 0 | 21 | 0.0% |
| EE202 · December 2019 (Supplementary) | 0 | 19 | 0.0% |
| EE202 · September 2020 (Supplementary) | 0 | 14 | 0.0% |
| EE203 · April 2018 (Supplementary) | 5 | 5 | 100.0% |
| EE203 · December 2020 (Supplementary) | 18 | 18 | 100.0% |
| EE203 · December 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE203 · December 2023 (Supplementary) | 16 | 15 | 106.7% |
| EE203 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| EE203 · May 2019 (Supplementary) | 24 | 23 | 104.3% |
| EE203 · September 2020 (Supplementary) | 24 | 23 | 104.3% |
| EE204 · August 2021 (Supplementary) | 0 | 16 | 0.0% |
| EE204 · December 2018 (Supplementary) | 0 | 16 | 0.0% |
| EE204 · December 2019 (Supplementary) | 0 | 20 | 0.0% |
| EE204 · June 2022 (Supplementary) | 0 | 8 | 0.0% |
| EE204 · September 2020 (Supplementary) | 0 | 16 | 0.0% |
| EE205 · April 2018 (Supplementary) | 0 | 13 | 0.0% |
| EE205 · December 2020 (Supplementary) | 1 | 17 | 5.9% |
| EE205 · December 2022 (Supplementary) | 1 | 19 | 5.3% |
| EE205 · December 2023 (Supplementary) | 0 | 16 | 0.0% |
| EE205 · January 2022 (Supplementary) | 0 | 14 | 0.0% |
| EE205 · May 2019 (Supplementary) | 0 | 12 | 0.0% |
| EE205 · September 2020 (Supplementary) | 1 | 15 | 6.7% |
| EE206 · August 2021 (Supplementary) | 0 | 20 | 0.0% |
| EE206 · December 2018 (Supplementary) | 0 | 17 | 0.0% |
| EE206 · December 2019 (Supplementary) | 0 | 16 | 0.0% |
| EE206 · June 2022 (Supplementary) | 0 | 15 | 0.0% |
| EE206 · September 2020 (Supplementary) | 0 | 19 | 0.0% |
| EE207 · April 2018 (Supplementary) | 21 | 21 | 100.0% |
| EE207 · December 2020 (Supplementary) | 20 | 18 | 111.1% |
| EE207 · December 2022 (Supplementary) | 20 | 18 | 111.1% |
| EE207 · December 2023 (Supplementary) | 20 | 20 | 100.0% |
| EE207 · January 2022 (Supplementary) | 14 | 12 | 116.7% |
| EE207 · June 2024 (Supplementary) | 14 | 14 | 100.0% |
| EE207 · May 2019 (Supplementary) | 23 | 19 | 121.1% |
| EE207 · September 2020 (Supplementary) | 14 | 13 | 107.7% |
| EE208 · August 2021 (Supplementary) | 0 | 13 | 0.0% |
| EE208 · December 2018 (Supplementary) | 0 | 13 | 0.0% |
| EE208 · December 2019 (Supplementary) | 1 | 10 | 10.0% |
| EE208 · June 2022 (Supplementary) | 1 | 18 | 5.6% |
| EE208 · September 2020 (Supplementary) | 1 | 8 | 12.5% |
| EE209 · December 2022 (Supplementary) | 0 | 34 | 0.0% |
| EE209 · December 2023 (Supplementary) | 0 | 26 | 0.0% |
| EE209 · June 2024 (Supplementary) | 0 | 20 | 0.0% |
| EE209 · September 2020 (Supplementary) | 0 | 28 | 0.0% |
| EE301 · April 2018 (Supplementary) | 1 | 28 | 3.6% |
| EE301 · January 2022 (Supplementary) | 0 | 19 | 0.0% |
| EE301 · January 2023 (Supplementary) | 1 | 25 | 4.0% |
| EE301 · September 2020 (Supplementary) | 0 | 13 | 0.0% |
| EE302 · December 2019 (Supplementary) | 0 | 12 | 0.0% |
| EE302 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| EE302 · May 2022 (Supplementary) | 0 | 13 | 0.0% |
| EE302 · May 2023 (Supplementary) | 0 | 22 | 0.0% |
| EE302 · May 2024 (Supplementary) | 0 | 9 | 0.0% |
| EE302 · September 2020 (Supplementary) | 0 | 25 | 0.0% |
| EE303 · April 2018 (Supplementary) | 0 | 10 | 0.0% |
| EE303 · December 2023 (Supplementary) | 0 | 8 | 0.0% |
| EE303 · January 2023 (Supplementary) | 0 | 11 | 0.0% |
| EE303 · May 2019 (Supplementary) | 1 | 13 | 7.7% |
| EE303 · September 2020 (Supplementary) | 1 | 20 | 5.0% |
| EE304 · December 2019 (Supplementary) | 0 | 14 | 0.0% |
| EE304 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| EE304 · May 2023 (Supplementary) | 0 | 13 | 0.0% |
| EE304 · May 2024 (Supplementary) | 1 | 16 | 6.2% |
| EE304 · September 2020 (Supplementary) | 1 | 8 | 12.5% |
| EE305 · April 2018 (Supplementary) | 26 | 25 | 104.0% |
| EE305 · December 2023 (Supplementary) | 17 | 15 | 113.3% |
| EE305 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EE305 · January 2023 (Supplementary) | 23 | 22 | 104.5% |
| EE305 · June 2024 (Supplementary) | 23 | 22 | 104.5% |
| EE305 · May 2019 (Supplementary) | 26 | 26 | 100.0% |
| EE305 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| EE306 · December 2019 (Supplementary) | 0 | 12 | 0.0% |
| EE306 · January 2024 (Supplementary) | 1 | 18 | 5.6% |
| EE306 · May 2022 (Supplementary) | 1 | 16 | 6.2% |
| EE306 · May 2023 (Supplementary) | 0 | 17 | 0.0% |
| EE306 · September 2020 (Supplementary) | 0 | 20 | 0.0% |
| EE307 · April 2018 (Supplementary) | 0 | 18 | 0.0% |
| EE307 · December 2023 (Supplementary) | 0 | 17 | 0.0% |
| EE307 · January 2022 (Supplementary) | 0 | 10 | 0.0% |
| EE307 · January 2023 (Supplementary) | 1 | 15 | 6.7% |
| EE307 · June 2024 (Supplementary) | 0 | 12 | 0.0% |
| EE307 · May 2019 (Supplementary) | 0 | 8 | 0.0% |
| EE307 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| EE308 · December 2019 (Supplementary) | 20 | 19 | 105.3% |
| EE308 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| EE308 · May 2022 (Supplementary) | 17 | 17 | 100.0% |
| EE308 · May 2023 (Supplementary) | 24 | 23 | 104.3% |
| EE308 · May 2024 (Supplementary) | 22 | 21 | 104.8% |
| EE308 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| EE309 · April 2018 (Supplementary) | 0 | 15 | 0.0% |
| EE309 · December 2023 (Supplementary) | 0 | 14 | 0.0% |
| EE309 · January 2022 (Supplementary) | 1 | 11 | 9.1% |
| EE309 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| EE309 · May 2019 (Supplementary) | 0 | 12 | 0.0% |
| EE309 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| EE311 · April 2018 (Supplementary) | 0 | 64 | 0.0% |
| EE311 · December 2023 (Supplementary) | 0 | 48 | 0.0% |
| EE311 · January 2022 (Supplementary) | 0 | 6 | 0.0% |
| EE311 · January 2023 (Supplementary) | 0 | 16 | 0.0% |
| EE311 · June 2024 (Supplementary) | 0 | 28 | 0.0% |
| EE311 · May 2019 (Supplementary) | 0 | 32 | 0.0% |
| EE311 · September 2020 (Supplementary) | 0 | 24 | 0.0% |
| EE365 · September 2020 (Supplementary) | 1 | 11 | 9.1% |
| EE366 · December 2019 (Supplementary) | 0 | 16 | 0.0% |
| EE366 · May 2022 (Supplementary) | 1 | 20 | 5.0% |
| EE366 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EE367 · April 2018 (Supplementary) | 0 | 19 | 0.0% |
| EE367 · January 2022 (Supplementary) | 1 | 11 | 9.1% |
| EE367 · January 2023 (Supplementary) | 0 | 18 | 0.0% |
| EE367 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| EE367 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| EE369 · January 2022 (Supplementary) | 1 | 10 | 10.0% |
| EE369 · January 2023 (Supplementary) | 0 | 14 | 0.0% |
| EE369 · September 2020 (Supplementary) | 0 | 19 | 0.0% |
| EE372 · December 2019 (Supplementary) | 0 | 16 | 0.0% |
| EE372 · May 2022 (Supplementary) | 0 | 12 | 0.0% |
| EE372 · September 2020 (Supplementary) | 0 | 26 | 0.0% |
| EE401 · August 2021 (Supplementary) | 22 | 20 | 110.0% |
| EE401 · December 2023 (Supplementary) | 20 | 17 | 117.6% |
| EE401 · January 2023 (Supplementary) | 22 | 22 | 100.0% |
| EE401 · June 2022 (Supplementary) | 22 | 21 | 104.8% |
| EE401 · June 2024 (Supplementary) | 14 | 12 | 116.7% |
| EE401 · May 2019 (Supplementary) | 21 | 21 | 100.0% |
| EE401 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EE402 · August 2021 (Supplementary) | 0 | 18 | 0.0% |
| EE402 · June 2023 (Supplementary) | 0 | 11 | 0.0% |
| EE402 · October 2019 (Supplementary) | 0 | 15 | 0.0% |
| EE402 · October 2022 (Supplementary) | 0 | 20 | 0.0% |
| EE402 · September 2020 (Supplementary) | 0 | 19 | 0.0% |
| EE403 · January 2023 (Supplementary) | 1 | 15 | 6.7% |
| EE403 · June 2022 (Supplementary) | 0 | 24 | 0.0% |
| EE403 · May 2019 (Supplementary) | 0 | 18 | 0.0% |
| EE403 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| EE404 · August 2021 (Supplementary) | 1 | 8 | 12.5% |
| EE404 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| EE404 · June 2023 (Supplementary) | 0 | 19 | 0.0% |
| EE404 · May 2024 (Supplementary) | 1 | 18 | 5.6% |
| EE404 · October 2019 (Supplementary) | 1 | 16 | 6.2% |
| EE404 · October 2022 (Supplementary) | 1 | 8 | 12.5% |
| EE404 · September 2020 (Supplementary) | 1 | 8 | 12.5% |
| EE405 · August 2021 (Supplementary) | 0 | 13 | 0.0% |
| EE405 · January 2023 (Supplementary) | 1 | 8 | 12.5% |
| EE405 · June 2022 (Supplementary) | 1 | 22 | 4.5% |
| EE405 · May 2019 (Supplementary) | 1 | 26 | 3.8% |
| EE405 · September 2020 (Supplementary) | 1 | 14 | 7.1% |
| EE407 · August 2021 (Supplementary) | 1 | 14 | 7.1% |
| EE407 · December 2023 (Supplementary) | 1 | 7 | 14.3% |
| EE407 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| EE407 · June 2022 (Supplementary) | 0 | 11 | 0.0% |
| EE407 · May 2019 (Supplementary) | 0 | 15 | 0.0% |
| EE407 · May 2024 (Supplementary) | 0 | 9 | 0.0% |
| EE407 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| EE409 · December 2023 (Supplementary) | 0 | 10 | 0.0% |
| EE409 · January 2023 (Supplementary) | 0 | 20 | 0.0% |
| EE409 · June 2022 (Supplementary) | 0 | 8 | 0.0% |
| EE409 · May 2019 (Supplementary) | 0 | 19 | 0.0% |
| EE409 · May 2024 (Supplementary) | 0 | 19 | 0.0% |
| EE409 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| EE465 · December 2023 (Supplementary) | 1 | 17 | 5.9% |
| EE465 · January 2023 (Supplementary) | 0 | 19 | 0.0% |
| EE465 · June 2022 (Supplementary) | 1 | 12 | 8.3% |
| EE465 · May 2019 (Supplementary) | 0 | 14 | 0.0% |
| EE465 · May 2024 (Supplementary) | 1 | 12 | 8.3% |
| EE465 · September 2020 (Supplementary) | 0 | 13 | 0.0% |
| EE469 · August 2021 (Supplementary) | 1 | 21 | 4.8% |
| EE469 · December 2023 (Supplementary) | 0 | 13 | 0.0% |
| EE469 · June 2022 (Supplementary) | 0 | 16 | 0.0% |
| EE469 · September 2020 (Supplementary) | 1 | 17 | 5.9% |
| EE474 · August 2021 (Supplementary) | 0 | 21 | 0.0% |
| EE474 · June 2023 (Supplementary) | 1 | 11 | 9.1% |
| EE474 · October 2019 (Supplementary) | 0 | 9 | 0.0% |
| EE474 · October 2022 (Supplementary) | 1 | 11 | 9.1% |
| EE474 · September 2020 (Supplementary) | 1 | 7 | 14.3% |
| EET201 · December 2023 (Supplementary) | 0 | 23 | 0.0% |
| EET201 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| EET201 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| EET202 · December 2025 (Supplementary) | 0 | 26 | 0.0% |
| EET202 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| EET202 · June 2023 (Supplementary) | 0 | 20 | 0.0% |
| EET202 · May 2026 (Supplementary) | 0 | 26 | 0.0% |
| EET203 · December 2025 (Supplementary) | 0 | 14 | 0.0% |
| EET203 · June 2026 (Supplementary) | 0 | 18 | 0.0% |
| EET204 · January 2024 (Supplementary) | 1 | 27 | 3.7% |
| EET204 · January 2026 (Supplementary) | 0 | 22 | 0.0% |
| EET204 · June 2023 (Supplementary) | 0 | 20 | 0.0% |
| EET205 · December 2023 (Supplementary) | 0 | 16 | 0.0% |
| EET205 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| EET205 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| EET206 · December 2025 (Supplementary) | 0 | 16 | 0.0% |
| EET206 · January 2024 (Supplementary) | 0 | 22 | 0.0% |
| EET206 · June 2023 (Supplementary) | 0 | 19 | 0.0% |
| EET206 · May 2026 (Supplementary) | 0 | 22 | 0.0% |
| EET301 · June 2024 (Supplementary) | 0 | 24 | 0.0% |
| EET301 · June 2026 (Supplementary) | 0 | 26 | 0.0% |
| EET301 · May 2025 (Supplementary) | 0 | 20 | 0.0% |
| EET302 · December 2025 (Supplementary) | 0 | 15 | 0.0% |
| EET302 · January 2024 (Supplementary) | 1 | 20 | 5.0% |
| EET302 · May 2023 (Supplementary) | 0 | 24 | 0.0% |
| EET303 · June 2024 (Supplementary) | 0 | 22 | 0.0% |
| EET303 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| EET303 · May 2025 (Supplementary) | 0 | 30 | 0.0% |
| EET304 · December 2025 (Supplementary) | 0 | 25 | 0.0% |
| EET304 · Jarnary 2024 (Supplementary) | 0 | 20 | 0.0% |
| EET304 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| EET305 · June 2026 (Supplementary) | 0 | 23 | 0.0% |
| EET306 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| EET306 · January 2024 (Supplementary) | 0 | 19 | 0.0% |
| EET306 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| EET307 · June 2026 (Supplementary) | 0 | 22 | 0.0% |
| EET307 · May 2025 (Supplementary) | 0 | 26 | 0.0% |
| EET312 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| EET312 · May 2023 (Supplementary) | 1 | 20 | 5.0% |
| EET322 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| EET401 · April 2025 (Supplementary) | 1 | 20 | 5.0% |
| EET401 · May 2023 (Supplementary) | 0 | 27 | 0.0% |
| EET401 · May 2024 (Supplementary) | 1 | 18 | 5.6% |
| EET401 · May 2026 (Supplementary) | 0 | 27 | 0.0% |
| EET402 · September 2025 (Supplementary) | 1 | 18 | 5.6% |
| EET402 · September 2026 (Supplementary) | 1 | 20 | 5.0% |
| EET413 · May 2023 (Supplementary) | 1 | 14 | 7.1% |
| EET413 · May 2024 (Supplementary) | 1 | 28 | 3.6% |
| EET418 · August 2024 (Supplementary) | 0 | 21 | 0.0% |
| EET418042502 · September 2026 (Supplementary) | 1 | 18 | 5.6% |
| EET424 · October 2023 (Supplementary) | 1 | 24 | 4.2% |
| EET424 · September 2026 (Supplementary) | 1 | 19 | 5.3% |
| EET425 · September 2025 (Supplementary) | 1 | 24 | 4.2% |
| EET426 · September 2025 (Supplementary) | 1 | 19 | 5.3% |
| EET426 · September 2026 (Supplementary) | 1 | 11 | 9.1% |
| EET463 · April 2025 (Supplementary) | 1 | 24 | 4.2% |
| EET463 · May 2024 (Supplementary) | 1 | 26 | 3.8% |
| EET463 · May 2026 (Supplementary) | 1 | 14 | 7.1% |
| EST200 · December 2023 (Supplementary) | 147 | 140 | 105.0% |
| EST200 · December 2025 (Supplementary) | 140 | 140 | 100.0% |
| EST200 · January 2024 (Supplementary) | 126 | 119 | 105.9% |
| EST200 · January 2026 (Supplementary) | 147 | 140 | 105.0% |
| EST200 · June 2023 (Supplementary) | 105 | 91 | 115.4% |
| EST200 · June 2026 (Supplementary) | 133 | 133 | 100.0% |
| EST200 · May 2025 (Supplementary) | 105 | 98 | 107.1% |
| GAEST305 · May 2026 (Supplementary) | 1 | 8 | 12.5% |
| GAMAT301 · May 2026 (Supplementary) | 0 | 9 | 0.0% |
| GNEST305 · May 2026 (Supplementary) | 1 | 8 | 12.5% |
| GYMAT301 · May 2026 (Supplementary) | 1 | 6 | 16.7% |
| HS200 · August 2021 (Supplementary) | 20 | 20 | 100.0% |
| HS200 · December 2019 (Supplementary) | 105 | 95 | 110.5% |
| HS200 · December 2020 (Supplementary) | 115 | 110 | 104.5% |
| HS200 · December 2022 (Supplementary) | 100 | 90 | 111.1% |
| HS200 · December 2023 (Supplementary) | 75 | 60 | 125.0% |
| HS200 · January 2022 (Supplementary) | 65 | 70 | 92.9% |
| HS200 · January 2024 (Supplementary) | 80 | 70 | 114.3% |
| HS200 · June 2022 (Supplementary) | 60 | 70 | 85.7% |
| HS200 · June 2024 (Supplementary) | 0 | 85 | 0.0% |
| HS200 · May 2019 (Supplementary) | 120 | 110 | 109.1% |
| HS200 · May 2023 (Supplementary) | 105 | 95 | 110.5% |
| HS200 · May 2024 (Supplementary) | 130 | 120 | 108.3% |
| HS200 · September 2020 (Supplementary) | 65 | 55 | 118.2% |
| HS210 · December 2019 (Supplementary) | 0 | 12 | 0.0% |
| HS210 · December 2023 (Supplementary) | 0 | 6 | 0.0% |
| HS210 · June 2022 (Supplementary) | 0 | 6 | 0.0% |
| HS210 · May 2019 (Supplementary) | 0 | 42 | 0.0% |
| HS210 · September 2020 (Supplementary) | 0 | 30 | 0.0% |
| HS300 · December 2019 (Supplementary) | 0 | 24 | 0.0% |
| HS300 · December 2023 (Supplementary) | 0 | 24 | 0.0% |
| HS300 · January 2022 (Supplementary) | 0 | 120 | 0.0% |
| HS300 · January 2023 (Supplementary) | 0 | 96 | 0.0% |
| HS300 · January 2024 (Supplementary) | 0 | 198 | 0.0% |
| HS300 · May 2019 (Supplementary) | 6 | 90 | 6.7% |
| HS300 · May 2022 (Supplementary) | 6 | 24 | 25.0% |
| HS300 · May 2023 (Supplementary) | 0 | 12 | 0.0% |
| HS300 · May 2024 (Supplementary) | 0 | 12 | 0.0% |
| HS300 · September 2020 (Supplementary) | 0 | 30 | 0.0% |
| HUT200 · December 2023 (Supplementary) | 0 | 119 | 0.0% |
| HUT200 · December 2025 (Supplementary) | 0 | 140 | 0.0% |
| HUT200 · January 2024 (Supplementary) | 0 | 63 | 0.0% |
| HUT200 · June 2023 (Supplementary) | 7 | 63 | 11.1% |
| HUT200 · June 2026 (Supplementary) | 0 | 140 | 0.0% |
| HUT200 · May 2025 (Supplementary) | 0 | 77 | 0.0% |
| HUT300 · December 2025 (Supplementary) | 0 | 96 | 0.0% |
| HUT300 · January 2024 (Supplementary) | 0 | 84 | 0.0% |
| HUT300 · June 2026 (Supplementary) | 4 | 60 | 6.7% |
| HUT300 · May 2023 (Supplementary) | 0 | 84 | 0.0% |
| HUT310 · December 2025 (Supplementary) | 0 | 54 | 0.0% |
| HUT310 · January 2024 (Supplementary) | 3 | 33 | 9.1% |
| HUT310 · June 2026 (Supplementary) | 3 | 51 | 5.9% |
| HUT310 · May 2023 (Supplementary) | 3 | 66 | 4.5% |
| IE306 · December 2019 (Supplementary) | 0 | 21 | 0.0% |
| IE306 · December 2021 (Supplementary) | 0 | 2 | 0.0% |
| IE306 · May 2019 (Supplementary) | 0 | 6 | 0.0% |
| IE306 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| MA201 · April 2018 (Supplementary) | 0 | 72 | 0.0% |
| MA201 · December 2020 (Supplementary) | 0 | 48 | 0.0% |
| MA201 · December 2022 (Supplementary) | 0 | 42 | 0.0% |
| MA201 · December 2023 (Supplementary) | 0 | 78 | 0.0% |
| MA201 · January 2022 (Supplementary) | 6 | 36 | 16.7% |
| MA201 · June 2024 (Supplementary) | 0 | 54 | 0.0% |
| MA201 · May 2019 (Supplementary) | 0 | 48 | 0.0% |
| MA201 · September 2020 (Supplementary) | 0 | 54 | 0.0% |
| MA202 · August 2021 (Supplementary) | 119 | 119 | 100.0% |
| MA202 · December 2018 (Supplementary) | 147 | 140 | 105.0% |
| MA202 · December 2019 (Supplementary) | 168 | 168 | 100.0% |
| MA202 · January 2024 (Supplementary) | 35 | 28 | 125.0% |
| MA202 · June 2022 (Supplementary) | 147 | 140 | 105.0% |
| MA202 · May 2023 (Supplementary) | 49 | 49 | 100.0% |
| MA202 · May 2024 (Supplementary) | 140 | 126 | 111.1% |
| MA202 · September 2020 (Supplementary) | 126 | 119 | 105.9% |
| MA204 · December 2018 (Supplementary) | 100 | 84 | 119.0% |
| MA204 · December 2019 (Supplementary) | 64 | 64 | 100.0% |
| MA204 · January 2024 (Supplementary) | 56 | 56 | 100.0% |
| MA204 · June 2022 (Supplementary) | 76 | 76 | 100.0% |
| MA204 · May 2023 (Supplementary) | 68 | 68 | 100.0% |
| MA204 · May 2024 (Supplementary) | 44 | 44 | 100.0% |
| MA204 · September 2020 (Supplementary) | 68 | 68 | 100.0% |
| MA205 · August 2021 (Supplementary) | 0 | 13 | 0.0% |
| MAT201 · December 2025 (Supplementary) | 0 | 56 | 0.0% |
| MAT201 · June 2026 (Supplementary) | 0 | 56 | 0.0% |
| MAT202 · December 2025 (Supplementary) | 0 | 72 | 0.0% |
| MAT202 · January 2024 (Supplementary) | 0 | 36 | 0.0% |
| MAT202 · June 2023 (Supplementary) | 3 | 90 | 3.3% |
| MAT202 · May 2026 (Supplementary) | 0 | 36 | 0.0% |
| MAT203 · December 2025 (Supplementary) | 0 | 60 | 0.0% |
| MAT203 · June 2026 (Supplementary) | 0 | 64 | 0.0% |
| MAT204 · January 2024 (Supplementary) | 4 | 104 | 3.8% |
| MAT204 · January 2026 (Supplementary) | 0 | 84 | 0.0% |
| MAT204 · June 2023 (Supplementary) | 0 | 52 | 0.0% |
| MAT204 · May 2026 (Supplementary) | 0 | 116 | 0.0% |
| MAT206 · December 2025 (Supplementary) | 0 | 76 | 0.0% |
| MAT206 · January 2024 (Supplementary) | 72 | 72 | 100.0% |
| MAT206 · June 2023 (Supplementary) | 60 | 60 | 100.0% |
| MAT206 · May 2026 (Supplementary) | 100 | 104 | 96.2% |
| MAT236 · January 2024 (Supplementary) | 1 | 30 | 3.3% |
| MAT236 · June 2023 (Supplementary) | 2 | 27 | 7.4% |
| MAT256 · January 2024 (Supplementary) | 96 | 76 | 126.3% |
| MAT256 · January 2026 (Supplementary) | 58 | 56 | 103.6% |
| MAT256 · June 2023 (Supplementary) | 42 | 42 | 100.0% |
| MAT256 · May 2026 (Supplementary) | 96 | 64 | 150.0% |
| MAT266 · May 2026 (Supplementary) | 0 | 3 | 0.0% |
| MCN201 · December 2023 (Supplementary) | 0 | 68 | 0.0% |
| MCN201 · December 2025 (Supplementary) | 0 | 80 | 0.0% |
| MCN201 · June 2026 (Supplementary) | 0 | 76 | 0.0% |
| MCN201 · May 2025 (Supplementary) | 0 | 52 | 0.0% |
| MCN202 · January 2024 (Supplementary) | 0 | 75 | 0.0% |
| MCN202 · January 2026 (Supplementary) | 0 | 60 | 0.0% |
| MCN202 · June 2023 (Supplementary) | 3 | 30 | 10.0% |
| MCN202 · May 2026 (Supplementary) | 0 | 27 | 0.0% |
| MCN301 · June 2026 (Supplementary) | 0 | 48 | 0.0% |
| MCN401 · April 2025 (Supplementary) | 0 | 23 | 0.0% |
| MCN401 · May 2023 (Supplementary) | 0 | 15 | 0.0% |
| MCN401 · May 2024 (Supplementary) | 1 | 15 | 6.7% |
| MCN401 · May 2026 (Supplementary) | 0 | 19 | 0.0% |
| ME200 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| ME200 · December 2019 (Supplementary) | 22 | 20 | 110.0% |
| ME200 · December 2020 (Supplementary) | 22 | 22 | 100.0% |
| ME200 · December 2022 (Supplementary) | 50 | 48 | 104.2% |
| ME200 · January 2022 (Supplementary) | 22 | 18 | 122.2% |
| ME200 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ME200 · Lune 2022 (Supplementary) | 20 | 20 | 100.0% |
| ME200 · May 2023 (Supplementary) | 48 | 44 | 109.1% |
| ME200 · May 2024 (Supplementary) | 36 | 30 | 120.0% |
| ME200 · September 2020 (Supplementary) | 14 | 12 | 116.7% |
| ME201 · April 2018 (Supplementary) | 0 | 13 | 0.0% |
| ME201 · December 2020 (Supplementary) | 0 | 11 | 0.0% |
| ME201 · December 2022 (Supplementary) | 1 | 8 | 12.5% |
| ME201 · December 2023 (Supplementary) | 0 | 5 | 0.0% |
| ME201 · Jannary 2022 (Supplementary) | 0 | 13 | 0.0% |
| ME201 · June 2024 (Supplementary) | 0 | 9 | 0.0% |
| ME201 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| ME201 · September 2020 (Supplementary) | 0 | 15 | 0.0% |
| ME202 · August 2021 (Supplementary) | 0 | 8 | 0.0% |
| ME202 · December 2018 (Supplementary) | 0 | 6 | 0.0% |
| ME202 · December 2019 (Supplementary) | 1 | 25 | 4.0% |
| ME202 · January 2024 (Supplementary) | 0 | 6 | 0.0% |
| ME202 · June 2022 (Supplementary) | 1 | 11 | 9.1% |
| ME202 · May 2023 (Supplementary) | 0 | 9 | 0.0% |
| ME202 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| ME202 · September 2020 (Supplementary) | 0 | 10 | 0.0% |
| ME203 · April 2018 (Supplementary) | 0 | 19 | 0.0% |
| ME203 · December 2020 (Supplementary) | 0 | 8 | 0.0% |
| ME203 · December 2022 (Supplementary) | 0 | 8 | 0.0% |
| ME203 · December 2023 (Supplementary) | 0 | 12 | 0.0% |
| ME203 · January 2022 (Supplementary) | 0 | 8 | 0.0% |
| ME203 · June 2024 (Supplementary) | 0 | 13 | 0.0% |
| ME203 · May 2019 (Supplementary) | 0 | 7 | 0.0% |
| ME203 · September 2020 (Supplementary) | 0 | 16 | 0.0% |
| ME204 · August 2021 (Supplementary) | 0 | 2 | 0.0% |
| ME204 · December 2018 (Supplementary) | 0 | 18 | 0.0% |
| ME204 · December 2019 (Supplementary) | 1 | 12 | 8.3% |
| ME204 · January 2024 (Supplementary) | 0 | 12 | 0.0% |
| ME204 · June 2022 (Supplementary) | 0 | 13 | 0.0% |
| ME204 · May 2023 (Supplementary) | 0 | 19 | 0.0% |
| ME204 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| ME204 · September 2020 (Supplementary) | 0 | 22 | 0.0% |
| ME205 · April 2018 (Supplementary) | 0 | 23 | 0.0% |
| ME205 · December 2020 (Supplementary) | 0 | 20 | 0.0% |
| ME205 · December 2022 (Supplementary) | 0 | 6 | 0.0% |
| ME205 · January 2022 (Supplementary) | 0 | 5 | 0.0% |
| ME205 · May 2019 (Supplementary) | 0 | 11 | 0.0% |
| ME205 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| ME206 · August 2021 (Supplementary) | 17 | 16 | 106.2% |
| ME206 · December 2018 (Supplementary) | 22 | 22 | 100.0% |
| ME206 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| ME206 · January 2024 (Supplementary) | 32 | 21 | 152.4% |
| ME206 · June 2022 (Supplementary) | 9 | 9 | 100.0% |
| ME206 · May 2023 (Supplementary) | 15 | 15 | 100.0% |
| ME206 · May 2024 (Supplementary) | 23 | 22 | 104.5% |
| ME206 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| ME210 · August 2021 (Supplementary) | 2 | 16 | 12.5% |
| ME210 · December 2019 (Supplementary) | 0 | 8 | 0.0% |
| ME210 · December 2020 (Supplementary) | 2 | 14 | 14.3% |
| ME210 · December 2022 (Supplementary) | 0 | 36 | 0.0% |
| ME210 · December 2023 (Supplementary) | 0 | 10 | 0.0% |
| ME210 · January 2022 (Supplementary) | 0 | 10 | 0.0% |
| ME210 · January 2024 (Supplementary) | 2 | 4 | 50.0% |
| ME210 · Jvne 2022 (Supplementary) | 0 | 16 | 0.0% |
| ME210 · May 2019 (Supplementary) | 0 | 20 | 0.0% |
| ME210 · May 2023 (Supplementary) | 2 | 20 | 10.0% |
| ME210 · May 2024 (Supplementary) | 0 | 26 | 0.0% |
| ME210 · September 2020 (Supplementary) | 2 | 36 | 5.6% |
| ME211 · December 2020 (Supplementary) | 0 | 7 | 0.0% |
| ME220 · August 2021 (Supplementary) | 8 | 8 | 100.0% |
| ME220 · December 2018 (Supplementary) | 18 | 16 | 112.5% |
| ME220 · December 2019 (Supplementary) | 4 | 4 | 100.0% |
| ME220 · December 2023 (Supplementary) | 52 | 50 | 104.0% |
| ME220 · January 2022 (Supplementary) | 2 | 2 | 100.0% |
| ME220 · January 2023 (Supplementary) | 44 | 40 | 110.0% |
| ME220 · June 2022 (Supplementary) | 54 | 52 | 103.8% |
| ME220 · May 2023 (Supplementary) | 34 | 34 | 100.0% |
| ME220 · September 2020 (Supplementary) | 24 | 24 | 100.0% |
| ME301 · April 2018 (Supplementary) | 0 | 24 | 0.0% |
| ME301 · December 2023 (Supplementary) | 0 | 16 | 0.0% |
| ME301 · January 2022 (Supplementary) | 0 | 18 | 0.0% |
| ME301 · January 2023 (Supplementary) | 0 | 30 | 0.0% |
| ME301 · June 2024 (Supplementary) | 0 | 14 | 0.0% |
| ME301 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| ME302 · December 2019 (Supplementary) | 0 | 9 | 0.0% |
| ME302 · January 2024 (Supplementary) | 0 | 20 | 0.0% |
| ME302 · May 2023 (Supplementary) | 0 | 12 | 0.0% |
| ME302 · May 2024 (Supplementary) | 0 | 18 | 0.0% |
| ME302 · September 2020 (Supplementary) | 0 | 7 | 0.0% |
| ME303 · April 2018 (Supplementary) | 0 | 15 | 0.0% |
| ME303 · December 2023 (Supplementary) | 0 | 17 | 0.0% |
| ME303 · January 2023 (Supplementary) | 0 | 5 | 0.0% |
| ME303 · June 2024 (Supplementary) | 0 | 12 | 0.0% |
| ME303 · May 2019 (Supplementary) | 0 | 15 | 0.0% |
| ME303 · September 2020 (Supplementary) | 0 | 21 | 0.0% |
| ME304 · December 2019 (Supplementary) | 0 | 8 | 0.0% |
| ME304 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| ME304 · May 2022 (Supplementary) | 0 | 9 | 0.0% |
| ME304 · May 2023 (Supplementary) | 0 | 8 | 0.0% |
| ME304 · May 2024 (Supplementary) | 0 | 12 | 0.0% |
| ME304 · September 2020 (Supplementary) | 1 | 20 | 5.0% |
| ME305 · April 2018 (Supplementary) | 0 | 10 | 0.0% |
| ME305 · December 2023 (Supplementary) | 0 | 3 | 0.0% |
| ME305 · January 2022 (Supplementary) | 0 | 5 | 0.0% |
| ME305 · January 2023 (Supplementary) | 0 | 6 | 0.0% |
| ME305 · May 2019 (Supplementary) | 1 | 9 | 11.1% |
| ME305 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| ME306 · December 2019 (Supplementary) | 1 | 6 | 16.7% |
| ME306 · May 2022 (Supplementary) | 1 | 13 | 7.7% |
| ME306 · May 2023 (Supplementary) | 0 | 5 | 0.0% |
| ME306 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| ME308 · December 2019 (Supplementary) | 0 | 20 | 0.0% |
| ME308 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| ME308 · May 2022 (Supplementary) | 1 | 18 | 5.6% |
| ME308 · May 2023 (Supplementary) | 1 | 9 | 11.1% |
| ME308 · September 2020 (Supplementary) | 0 | 15 | 0.0% |
| ME312 · December 2019 (Supplementary) | 0 | 12 | 0.0% |
| ME312 · January 2024 (Supplementary) | 0 | 18 | 0.0% |
| ME312 · May 2022 (Supplementary) | 0 | 16 | 0.0% |
| ME312 · May 2023 (Supplementary) | 0 | 12 | 0.0% |
| ME312 · September 2020 (Supplementary) | 0 | 25 | 0.0% |
| ME366 · December 2019 (Supplementary) | 0 | 24 | 0.0% |
| ME366 · May 2022 (Supplementary) | 0 | 4 | 0.0% |
| ME366 · May 2023 (Supplementary) | 0 | 2 | 0.0% |
| ME367 · April 2018 (Supplementary) | 0 | 16 | 0.0% |
| ME367 · January 2022 (Supplementary) | 1 | 25 | 4.0% |
| ME367 · January 2023 (Supplementary) | 0 | 4 | 0.0% |
| ME367 · May 2019 (Supplementary) | 0 | 10 | 0.0% |
| ME367 · September 2020 (Supplementary) | 1 | 15 | 6.7% |
| ME369 · January 2022 (Supplementary) | 0 | 28 | 0.0% |
| ME369 · May 2019 (Supplementary) | 0 | 3 | 0.0% |
| ME369 · September 2020 (Supplementary) | 1 | 18 | 5.6% |
| ME376 · December 2019 (Supplementary) | 0 | 17 | 0.0% |
| ME376 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| ME401 · August 2021 (Supplementary) | 0 | 13 | 0.0% |
| ME401 · December 2023 (Supplementary) | 0 | 11 | 0.0% |
| ME401 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| ME401 · June 2022 (Supplementary) | 0 | 11 | 0.0% |
| ME401 · May 2024 (Supplementary) | 1 | 10 | 10.0% |
| ME401 · Sept 2020 (Supplementary) | 0 | 17 | 0.0% |
| ME402 · August 2021 (Supplementary) | 0 | 10 | 0.0% |
| ME402 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| ME402 · June 2023 (Supplementary) | 0 | 10 | 0.0% |
| ME402 · May 2024 (Supplementary) | 0 | 10 | 0.0% |
| ME402 · October 2019 (Supplementary) | 0 | 4 | 0.0% |
| ME402 · October 2022 (Supplementary) | 0 | 12 | 0.0% |
| ME402 · September 2020 (Supplementary) | 0 | 7 | 0.0% |
| ME403 · January 2023 (Supplementary) | 1 | 4 | 25.0% |
| ME403 · Jvne 2022 (Supplementary) | 0 | 5 | 0.0% |
| ME403 · May 2019 (Supplementary) | 0 | 2 | 0.0% |
| ME403 · September 2020 (Supplementary) | 0 | 7 | 0.0% |
| ME404 · August 2021 (Supplementary) | 0 | 36 | 0.0% |
| ME404 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| ME404 · June 2023 (Supplementary) | 0 | 7 | 0.0% |
| ME404 · October 2019 (Supplementary) | 0 | 3 | 0.0% |
| ME404 · October 2022 (Supplementary) | 0 | 6 | 0.0% |
| ME404 · September 2020 (Supplementary) | 0 | 31 | 0.0% |
| ME405 · August 2021 (Supplementary) | 14 | 12 | 116.7% |
| ME405 · December 2023 (Supplementary) | 36 | 34 | 105.9% |
| ME405 · January 2023 (Supplementary) | 18 | 18 | 100.0% |
| ME405 · June 2022 (Supplementary) | 15 | 13 | 115.4% |
| ME405 · June 2024 (Supplementary) | 27 | 26 | 103.8% |
| ME405 · May 2019 (Supplementary) | 18 | 19 | 94.7% |
| ME405 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| ME407 · August 2021 (Supplementary) | 0 | 18 | 0.0% |
| ME407 · December 2023 (Supplementary) | 0 | 1 | 0.0% |
| ME407 · January 2023 (Supplementary) | 0 | 5 | 0.0% |
| ME407 · June 2022 (Supplementary) | 0 | 1 | 0.0% |
| ME407 · May 2019 (Supplementary) | 0 | 2 | 0.0% |
| ME407 · May 2024 (Supplementary) | 0 | 5 | 0.0% |
| ME409 · December 2023 (Supplementary) | 0 | 15 | 0.0% |
| ME409 · January 2023 (Supplementary) | 0 | 13 | 0.0% |
| ME409 · June 2022 (Supplementary) | 1 | 24 | 4.2% |
| ME409 · May 2019 (Supplementary) | 0 | 9 | 0.0% |
| ME409 · May 2024 (Supplementary) | 0 | 10 | 0.0% |
| ME409 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| ME463 · August 2021 (Supplementary) | 0 | 15 | 0.0% |
| ME463 · December 2023 (Supplementary) | 0 | 11 | 0.0% |
| ME463 · January 2023 (Supplementary) | 0 | 21 | 0.0% |
| ME463 · June 2022 (Supplementary) | 0 | 17 | 0.0% |
| ME463 · May 2019 (Supplementary) | 0 | 17 | 0.0% |
| ME463 · September 2020 (Supplementary) | 0 | 2 | 0.0% |
| ME467 · May 2019 (Supplementary) | 0 | 8 | 0.0% |
| ME476 · August 2021 (Supplementary) | 0 | 14 | 0.0% |
| ME476 · June 2023 (Supplementary) | 0 | 25 | 0.0% |
| ME476 · October 2022 (Supplementary) | 0 | 15 | 0.0% |
| ME476 · September 2020 (Supplementary) | 0 | 18 | 0.0% |
| MET201 · December 2023 (Supplementary) | 0 | 18 | 0.0% |
| MET201 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| MET201 · June 2026 (Supplementary) | 0 | 17 | 0.0% |
| MET202 · January 2024 (Supplementary) | 0 | 20 | 0.0% |
| MET202 · January 2026 (Supplementary) | 0 | 20 | 0.0% |
| MET202 · June 2023 (Supplementary) | 1 | 21 | 4.8% |
| MET202 · May 2026 (Supplementary) | 0 | 6 | 0.0% |
| MET203 · December 2025 (Supplementary) | 0 | 17 | 0.0% |
| MET203 · June 2026 (Supplementary) | 0 | 15 | 0.0% |
| MET204 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| MET204 · January 2024 (Supplementary) | 0 | 13 | 0.0% |
| MET204 · June 2023 (Supplementary) | 1 | 22 | 4.5% |
| MET204 · May 2026 (Supplementary) | 1 | 28 | 3.6% |
| MET205 · December 2023 (Supplementary) | 0 | 29 | 0.0% |
| MET205 · December 2025 (Supplementary) | 0 | 27 | 0.0% |
| MET205 · June 2026 (Supplementary) | 0 | 17 | 0.0% |
| MET206 · December 2025 (Supplementary) | 0 | 22 | 0.0% |
| MET206 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| MET206 · June 2023 (Supplementary) | 0 | 26 | 0.0% |
| MET206 · May 2026 (Supplementary) | 0 | 6 | 0.0% |
| MET301 · June 2024 (Supplementary) | 0 | 29 | 0.0% |
| MET301 · June 2026 (Supplementary) | 0 | 24 | 0.0% |
| MET301 · May 2025 (Supplementary) | 0 | 21 | 0.0% |
| MET302 · December 2025 (Supplementary) | 0 | 20 | 0.0% |
| MET302 · January 2024 (Supplementary) | 0 | 19 | 0.0% |
| MET302 · May 2023 (Supplementary) | 0 | 15 | 0.0% |
| MET303 · June 2024 (Supplementary) | 0 | 25 | 0.0% |
| MET303 · June 2026 (Supplementary) | 0 | 24 | 0.0% |
| MET303 · May 2025 (Supplementary) | 0 | 29 | 0.0% |
| MET304 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| MET304 · January 2024 (Supplementary) | 1 | 19 | 5.3% |
| MET304 · May 2023 (Supplementary) | 0 | 19 | 0.0% |
| MET305 · June 2026 (Supplementary) | 0 | 22 | 0.0% |
| MET306 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| MET306 · January 2024 (Supplementary) | 1 | 9 | 11.1% |
| MET306 · May 2023 (Supplementary) | 1 | 20 | 5.0% |
| MET307 · June 2026 (Supplementary) | 1 | 17 | 5.9% |
| MET307 · May 2025 (Supplementary) | 2 | 29 | 6.9% |
| MET312 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| MET312 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| MET312 · May 2023 (Supplementary) | 1 | 26 | 3.8% |
| MET352 · January 2024 (Supplementary) | 0 | 23 | 0.0% |
| MET372 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| MET372 · January 2024 (Supplementary) | 0 | 20 | 0.0% |
| MET372 · May 2023 (Supplementary) | 1 | 24 | 4.2% |
| MET372 · May 2024 (Supplementary) | 0 | 19 | 0.0% |
| MET401 · April 2025 (Supplementary) | 0 | 11 | 0.0% |
| MET401 · May 2023 (Supplementary) | 1 | 12 | 8.3% |
| MET401 · May 2024 (Supplementary) | 0 | 15 | 0.0% |
| MET401 · May 2026 (Supplementary) | 0 | 24 | 0.0% |
| MET402 · August 2024 (Supplementary) | 0 | 12 | 0.0% |
| MET402 · October 2023 (Supplementary) | 0 | 14 | 0.0% |
| MET402 · September 2025 (Supplementary) | 0 | 27 | 0.0% |
| MET402 · September 2026 (Supplementary) | 0 | 21 | 0.0% |
| MET413 · May 2023 (Supplementary) | 1 | 25 | 4.0% |
| MET413 · May 2024 (Supplementary) | 0 | 25 | 0.0% |
| MET413 · May 2026 (Supplementary) | 0 | 23 | 0.0% |
| MET414 · August 2024 (Supplementary) | 0 | 21 | 0.0% |
| MET414 · September 2026 (Supplementary) | 0 | 19 | 0.0% |
| MET416 · September 2026 (Supplementary) | 0 | 18 | 0.0% |
| MET445 · April 2025 (Supplementary) | 1 | 22 | 4.5% |
| MET445 · May 2023 (Supplementary) | 1 | 25 | 4.0% |
| MET445 · May 2024 (Supplementary) | 0 | 28 | 0.0% |
| MET445 · May 2026 (Supplementary) | 0 | 23 | 0.0% |
| MET463 · April 2025 (Supplementary) | 1 | 19 | 5.3% |
| MET463 · May 2023 (Supplementary) | 0 | 15 | 0.0% |
| MET463 · May 2024 (Supplementary) | 1 | 13 | 7.7% |
| MET463 · May 2026 (Supplementary) | 0 | 26 | 0.0% |
| MET464 · September 2026 (Supplementary) | 0 | 22 | 0.0% |
| MET466 · October 2023 (Supplementary) | 0 | 21 | 0.0% |
| MET468 · August 2024 (Supplementary) | 0 | 5 | 0.0% |
| MET468 · September 2026 (Supplementary) | 0 | 20 | 0.0% |
| MET478 · October 2023 (Supplementary) | 0 | 22 | 0.0% |
| MP469 · January 2024 (Supplementary) | 0 | 42 | 0.0% |
| MP469 · June 2023 (Supplementary) | 0 | 78 | 0.0% |
| MP469 · May 2024 (Supplementary) | 0 | 54 | 0.0% |
| MP469 · October 2019 (Supplementary) | 0 | 18 | 0.0% |
| MP469 · October 2022 (Supplementary) | 6 | 12 | 50.0% |
| MP469 · September 2020 (Supplementary) | 0 | 24 | 0.0% |
| MR201 · December 2020 (Supplementary) | 0 | 15 | 0.0% |
| MR201 · December 2022 (Supplementary) | 0 | 11 | 0.0% |
| MR201 · January 2022 (Supplementary) | 0 | 10 | 0.0% |
| MR201 · May 2019 (Supplementary) | 0 | 20 | 0.0% |
| MR201 · September 2020 (Supplementary) | 0 | 9 | 0.0% |
| MR202 · August 2021 (Supplementary) | 0 | 2 | 0.0% |
| MR202 · December 2019 (Supplementary) | 0 | 14 | 0.0% |
| MR202 · January 2024 (Supplementary) | 0 | 13 | 0.0% |
| MR202 · June 2022 (Supplementary) | 1 | 13 | 7.7% |
| MR202 · May 2023 (Supplementary) | 0 | 13 | 0.0% |
| MR202 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| MR202 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| MR205 · December 2020 (Supplementary) | 0 | 11 | 0.0% |
| MR205 · December 2022 (Supplementary) | 0 | 13 | 0.0% |
| MR205 · December 2023 (Supplementary) | 0 | 11 | 0.0% |
| MR205 · January 2022 (Supplementary) | 1 | 12 | 8.3% |
| MR205 · June 2024 (Supplementary) | 10 | 25 | 40.0% |
| MR205 · May 2019 (Supplementary) | 0 | 7 | 0.0% |
| MR205 · September 2020 (Supplementary) | 0 | 8 | 0.0% |
| MR301 · December 2023 (Supplementary) | 1 | 9 | 11.1% |
| MR301 · January 2022 (Supplementary) | 1 | 13 | 7.7% |
| MR301 · January 2023 (Supplementary) | 0 | 12 | 0.0% |
| MR301 · June 2024 (Supplementary) | 0 | 3 | 0.0% |
| MR301 · September 2020 (Supplementary) | 1 | 13 | 7.7% |
| MR303 · December 2023 (Supplementary) | 0 | 8 | 0.0% |
| MR303 · January 2023 (Supplementary) | 1 | 13 | 7.7% |
| MR303 · June 2024 (Supplementary) | 0 | 14 | 0.0% |
| MR303 · September 2020 (Supplementary) | 1 | 19 | 5.3% |
| MR304 · January 2024 (Supplementary) | 0 | 8 | 0.0% |
| MR304 · May 2022 (Supplementary) | 0 | 10 | 0.0% |
| MR304 · May 2023 (Supplementary) | 0 | 5 | 0.0% |
| MR304 · May 2024 (Supplementary) | 1 | 8 | 12.5% |
| MR305 · January 2022 (Supplementary) | 0 | 19 | 0.0% |
| MR305 · January 2023 (Supplementary) | 0 | 11 | 0.0% |
| MR305 · June 2024 (Supplementary) | 0 | 1 | 0.0% |
| MR305 · September 2020 (Supplementary) | 0 | 11 | 0.0% |
| MR306 · May 2022 (Supplementary) | 0 | 18 | 0.0% |
| MR306 · May 2023 (Supplementary) | 0 | 17 | 0.0% |
| MR307 · December 2023 (Supplementary) | 0 | 7 | 0.0% |
| MR307 · January 2022 (Supplementary) | 0 | 16 | 0.0% |
| MR307 · January 2023 (Supplementary) | 0 | 17 | 0.0% |
| MR307 · September 2020 (Supplementary) | 0 | 12 | 0.0% |
| MR308 · May 2022 (Supplementary) | 0 | 5 | 0.0% |
| MR363 · December 2023 (Supplementary) | 0 | 14 | 0.0% |
| MR363 · January 2022 (Supplementary) | 0 | 13 | 0.0% |
| MR363 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| MR363 · June 2024 (Supplementary) | 1 | 17 | 5.9% |
| MR363 · September 2020 (Supplementary) | 0 | 15 | 0.0% |
| MR401 · January 2023 (Supplementary) | 1 | 18 | 5.6% |
| MR401 · June 2022 (Supplementary) | 1 | 16 | 6.2% |
| MR401 · May 2024 (Supplementary) | 0 | 10 | 0.0% |
| MR402 · August 2021 (Supplementary) | 1 | 13 | 7.7% |
| MR402 · June 2023 (Supplementary) | 0 | 10 | 0.0% |
| MR402 · May 2024 (Supplementary) | 0 | 20 | 0.0% |
| MR402 · October 2022 (Supplementary) | 1 | 13 | 7.7% |
| MR403 · August 2021 (Supplementary) | 1 | 13 | 7.7% |
| MR403 · January 2023 (Supplementary) | 0 | 15 | 0.0% |
| MR403 · June 2022 (Supplementary) | 1 | 17 | 5.9% |
| MR403 · May 2024 (Supplementary) | 0 | 20 | 0.0% |
| MR404 · August 2021 (Supplementary) | 0 | 12 | 0.0% |
| MR404 · June 2023 (Supplementary) | 1 | 9 | 11.1% |
| MR404 · May 2024 (Supplementary) | 1 | 16 | 6.2% |
| MR405 · January 2023 (Supplementary) | 0 | 10 | 0.0% |
| MR405 · Jwre 2022 (Supplementary) | 1 | 7 | 14.3% |
| MR405 · May 2024 (Supplementary) | 0 | 14 | 0.0% |
| MR407 · January 2023 (Supplementary) | 1 | 8 | 12.5% |
| MR407 · May 2024 (Supplementary) | 0 | 8 | 0.0% |
| MR409 · June 2022 (Supplementary) | 0 | 7 | 0.0% |
| MR409 · May 2024 (Supplementary) | 1 | 8 | 12.5% |
| MR465 · August 2021 (Supplementary) | 1 | 7 | 14.3% |
| MR465 · December 2023 (Supplementary) | 0 | 8 | 0.0% |
| MR465 · January 2023 (Supplementary) | 0 | 9 | 0.0% |
| MR465 · June 2022 (Supplementary) | 0 | 14 | 0.0% |
| MR465 · May 2024 (Supplementary) | 0 | 8 | 0.0% |
| MR468 · August 2021 (Supplementary) | 1 | 8 | 12.5% |
| MR468 · June 2023 (Supplementary) | 0 | 7 | 0.0% |
| MR468 · May 2024 (Supplementary) | 0 | 8 | 0.0% |
| MR469 · January 2023 (Supplementary) | 0 | 14 | 0.0% |
| MRT201 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| MRT201 · June 2024 (Supplementary) | 0 | 19 | 0.0% |
| MRT201 · June 2026 (Supplementary) | 0 | 21 | 0.0% |
| MRT202 · January 2024 (Supplementary) | 0 | 11 | 0.0% |
| MRT202 · January 2026 (Supplementary) | 0 | 21 | 0.0% |
| MRT202 · June 2023 (Supplementary) | 0 | 17 | 0.0% |
| MRT202 · May 2026 (Supplementary) | 1 | 30 | 3.3% |
| MRT203 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| MRT203 · June 2026 (Supplementary) | 0 | 18 | 0.0% |
| MRT204 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| MRT204 · January 2026 (Supplementary) | 0 | 19 | 0.0% |
| MRT204 · June 2023 (Supplementary) | 0 | 20 | 0.0% |
| MRT204 · May 2026 (Supplementary) | 0 | 25 | 0.0% |
| MRT205 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| MRT205 · June 2024 (Supplementary) | 0 | 26 | 0.0% |
| MRT205 · June 2026 (Supplementary) | 0 | 21 | 0.0% |
| MRT206 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| MRT206 · January 2026 (Supplementary) | 0 | 29 | 0.0% |
| MRT206 · June 2023 (Supplementary) | 1 | 25 | 4.0% |
| MRT206 · May 2026 (Supplementary) | 1 | 26 | 3.8% |
| MRT301 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| MRT302 · January 2024 (Supplementary) | 0 | 19 | 0.0% |
| MRT302 · May 2023 (Supplementary) | 0 | 20 | 0.0% |
| MRT303 · June 2024 (Supplementary) | 0 | 27 | 0.0% |
| MRT303 · June 2026 (Supplementary) | 0 | 24 | 0.0% |
| MRT303 · May 2025 (Supplementary) | 1 | 22 | 4.5% |
| MRT304 · December 2025 (Supplementary) | 0 | 16 | 0.0% |
| MRT304 · January 2024 (Supplementary) | 1 | 23 | 4.3% |
| MRT304 · May 2023 (Supplementary) | 0 | 25 | 0.0% |
| MRT305 · June 2026 (Supplementary) | 0 | 21 | 0.0% |
| MRT306 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| MRT306 · January 2024 (Supplementary) | 1 | 20 | 5.0% |
| MRT306 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| MRT307 · June 2026 (Supplementary) | 0 | 5 | 0.0% |
| MRT307 · May 2025 (Supplementary) | 0 | 18 | 0.0% |
| MRT322 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| MRT322 · January 2024 (Supplementary) | 0 | 2 | 0.0% |
| MRT342 · May 2024 (Supplementary) | 0 | 19 | 0.0% |
| MRT401 · April 2025 (Supplementary) | 0 | 20 | 0.0% |
| MRT401 · May 2024 (Supplementary) | 1 | 15 | 6.7% |
| MRT402 · September 2025 (Supplementary) | 0 | 27 | 0.0% |
| MRT433 · April 2025 (Supplementary) | 0 | 10 | 0.0% |
| MRT433 · May 2023 (Supplementary) | 0 | 7 | 0.0% |
| MRT433 · May 2026 (Supplementary) | 0 | 19 | 0.0% |
| MRT453 · May 2024 (Supplementary) | 0 | 7 | 0.0% |
| PBADT304 · May 2026 (Supplementary) | 0 | 9 | 0.0% |
| PBCCT304 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PBCET304 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PBCST304 · May 2026 (Supplementary) | 0 | 8 | 0.0% |
| PBECT304 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PBEET304 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PCAIT302 · May 2026 (Supplementary) | 0 | 8 | 0.0% |
| PCCET302 · May 2026 (Supplementary) | 1 | 10 | 10.0% |
| PCCET303 · May 2026 (Supplementary) | 1 | 8 | 12.5% |
| PCCST302 · May 2026 (Supplementary) | 0 | 8 | 0.0% |
| PCCST303 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PCECT302 · May 2026 (Supplementary) | 0 | 7 | 0.0% |
| PCECT303 · May 2026 (Supplementary) | 1 | 9 | 11.1% |
| PCEET302 · May 2026 (Supplementary) | 0 | 11 | 0.0% |
| PCEET303 · May 2026 (Supplementary) | 1 | 10 | 10.0% |
| RAT201 · December 2025 (Supplementary) | 0 | 24 | 0.0% |
| RAT201 · June 2024 (Supplementary) | 0 | 18 | 0.0% |
| RAT201 · June 2026 (Supplementary) | 0 | 27 | 0.0% |
| RAT202 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| RAT202 · January 2026 (Supplementary) | 0 | 27 | 0.0% |
| RAT202 · June 2023 (Supplementary) | 0 | 14 | 0.0% |
| RAT202 · May 2026 (Supplementary) | 0 | 13 | 0.0% |
| RAT203 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| RAT203 · June 2026 (Supplementary) | 0 | 18 | 0.0% |
| RAT204 · January 2024 (Supplementary) | 0 | 14 | 0.0% |
| RAT205 · December 2025 (Supplementary) | 0 | 17 | 0.0% |
| RAT205 · June 2024 (Supplementary) | 0 | 16 | 0.0% |
| RAT205 · June 2026 (Supplementary) | 0 | 23 | 0.0% |
| RAT206 · January 2024 (Supplementary) | 0 | 11 | 0.0% |
| RAT206 · January 2026 (Supplementary) | 0 | 22 | 0.0% |
| RAT206 · June 2023 (Supplementary) | 0 | 25 | 0.0% |
| RAT206 · May 2026 (Supplementary) | 1 | 28 | 3.6% |
| RAT301 · May 2025 (Supplementary) | 0 | 31 | 0.0% |
| RAT302 · December 2025 (Supplementary) | 0 | 23 | 0.0% |
| RAT302 · January 2024 (Supplementary) | 0 | 17 | 0.0% |
| RAT303 · June 2024 (Supplementary) | 0 | 25 | 0.0% |
| RAT303 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| RAT303 · May 2025 (Supplementary) | 0 | 30 | 0.0% |
| RAT304 · December 2025 (Supplementary) | 0 | 18 | 0.0% |
| RAT304 · January 2024 (Supplementary) | 1 | 23 | 4.3% |
| RAT305 · June 2026 (Supplementary) | 0 | 25 | 0.0% |
| RAT306 · December 2025 (Supplementary) | 0 | 19 | 0.0% |
| RAT306 · January 2024 (Supplementary) | 0 | 16 | 0.0% |
| RAT307 · June 2026 (Supplementary) | 0 | 16 | 0.0% |
| RAT307 · May 2025 (Supplementary) | 0 | 17 | 0.0% |
| RAT312 · January 2024 (Supplementary) | 1 | 21 | 4.8% |
| RAT342 · December 2025 (Supplementary) | 0 | 15 | 0.0% |
| RAT401 · May 2024 (Supplementary) | 0 | 27 | 0.0% |
| RAT401 · May 2026 (Supplementary) | 0 | 24 | 0.0% |
| RAT402 · August 2024 (Supplementary) | 0 | 8 | 0.0% |
| RAT418 · August 2024 (Supplementary) | 0 | 13 | 0.0% |
| RAT423 · May 2024 (Supplementary) | 1 | 12 | 8.3% |
| UCHUT346 · May 2026 (Supplementary) | 1 | 6 | 16.7% |
| UCHUT347 · May 2026 (Supplementary) | 0 | 7 | 0.0% |

## Checkpoint

- Last processed batch: ce203-0013
- Last batch file: batch-ce203-0013.json
- Updated at: 2026-12-18T13:35:19.252734+00:00
- Generator: SubQ Savant 1.4 (OpenCode)

## Notes

- Only schemes/branches with verified curriculum and papers can be answered;
  2016 and 2024 scheme papers are not yet in the dataset.
- Answers are AI-assisted model answers, not official KTU answer keys.
- Coverage is never rounded up: unanswered questions keep the percentage below 100.
