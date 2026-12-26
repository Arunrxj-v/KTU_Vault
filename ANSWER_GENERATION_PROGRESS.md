# Answer Generation Progress

Updated: 2026-12-26 17:22 UTC

Answers are authored during content preparation and stored permanently in
PostgreSQL. The running application never calls an AI model: "See Answer"
only reveals stored content.

## Overall

| Metric | Value |
|---|---|
| Total eligible questions | 53230 |
| Questions with stored answers | 51476 |
| Answer coverage | **96.7%** |
| Answers requiring review | 0 |
| Human-reviewed answers | 0 |
| Remaining unanswered | 1754 |
| Predicted questions answered | 907 / 921 (98.5%) |
| Open review jobs | 8003 |

## Scheme coverage

| Scheme | Answered | Eligible | Coverage |
|---|---|---|---|
| 2016 | 32958 | 33971 | 97.0% |
| 2019 | 41486 | 41509 | 99.9% |
| 2024 | 573 | 1185 | 48.4% |

## Branch coverage

| Branch | Answered | Eligible | Coverage |
|---|---|---|---|
| Artificial Intelligence and Data Science | 4875 | 4896 | 99.6% |
| CSE (Cyber Security) | 1312 | 1419 | 92.5% |
| Civil Engineering | 10129 | 10487 | 96.6% |
| Civil Transportation Engineering | 17 | 93 | 18.3% |
| Computer Science and Engineering | 13576 | 13906 | 97.6% |
| Electrical and Electronics Engineering | 11451 | 11638 | 98.4% |
| Electronics and Communication Engineering | 10348 | 10541 | 98.2% |
| Mechanical Engineering | 11065 | 11302 | 97.9% |
| Mechanical Engineering (Industrial Automation & Robotics) | 50 | 95 | 52.6% |
| Mechatronics Engineering | 7921 | 8067 | 98.2% |
| Robotics and Automation | 4273 | 4221 | 101.2% |

## Subject coverage

| Subject | Answered | Eligible | Coverage |
|---|---|---|---|
| 221ECE050 Sustainable Transportation | 0 | 10 | 0.0% |
| 221ECE056 Geoinformatics In Transportation Engineering | 0 | 14 | 0.0% |
| 221ECS002 Cloud Computing | 0 | 11 | 0.0% |
| 221ECS006 Advanced Computer Networks | 5 | 14 | 35.7% |
| 221EME036 Composite Materials | 1 | 13 | 7.7% |
| 221EME042 Production & Operations Management | 11 | 12 | 91.7% |
| 221EME043 Soft Computing Techniques | 7 | 7 | 100.0% |
| 221EME044 Nano And Micro Manufacturing | 1 | 4 | 25.0% |
| 221TCE004 Traffic Engineering | 0 | 5 | 0.0% |
| 221TCE009 Urban Transportation Planning | 17 | 17 | 100.0% |
| 221TCE010 Analysis And Design Of Pavement Systems | 0 | 12 | 0.0% |
| 221TCE100 Probability And Statistics | 0 | 35 | 0.0% |
| 221TCS001 Advanced Database Management | 21 | 30 | 70.0% |
| 221TCS002 Foundations Of Computer Science | 0 | 21 | 0.0% |
| 221TCS100 Advanced Machine Learning | 13 | 21 | 61.9% |
| 221TME007 Robotics And Automation | 11 | 16 | 68.8% |
| 221TME008 Cadcam | 18 | 20 | 90.0% |
| 221TME100 Computational Methods For Engineers | 1 | 23 | 4.3% |
| ADT301 Foundations Of Data Science | 146 | 140 | 104.3% |
| ADT302 Concepts In Big Data Analytics | 69 | 67 | 103.0% |
| ADT402 Business Analytics | 41 | 40 | 102.5% |
| ADT453 Information Extraction And Retrieval | 60 | 60 | 100.0% |
| AE306 Digital Signal Processing | 14 | 14 | 100.0% |
| AET206 Measurements And Instrumentation | 0 | 32 | 0.0% |
| AIT304 Robotics And Intelligent System | 95 | 95 | 100.0% |
| AIT307 Introduction To Artificial Intelligence | 123 | 118 | 104.2% |
| AIT322 Concepts In Computer Graphics And Image Processing | 103 | 103 | 100.0% |
| AIT362 Programming In R | 82 | 82 | 100.0% |
| AIT401 Foundations Of Deep Learning | 95 | 94 | 101.1% |
| AIT426 Mining Of Massive Datasets | 32 | 32 | 100.0% |
| AMT305 Introduction To Machine Learning | 302 | 296 | 102.0% |
| AMT416 Human Computer Interaction | 48 | 48 | 100.0% |
| AO401 Computational Fluid Dynamics | 8 | 7 | 114.3% |
| AO403 Aircraft Systems And Instruments | 2 | 2 | 100.0% |
| AO405 Finite Element Methods | 12 | 12 | 100.0% |
| BE100 Be 100 Engineering Mechanics | 210 | 210 | 100.0% |
| BE101 01 Introduction To Civil Engineering | 240 | 234 | 102.6% |
| BE102 Be 102 Design And Engineering | 132 | 126 | 104.8% |
| BE103 Be 103 Introduction To Sustainable Engineering | 330 | 330 | 100.0% |
| BE110 Engineering Graphics | 138 | 138 | 100.0% |
| BM362 Mechatronics | 4 | 4 | 100.0% |
| BT362 Sustainable Energy Processes | 342 | 342 | 100.0% |
| CCT292 Secure Mobile Application Development | 9 | 9 | 100.0% |
| CCT304 Cyber Forensics | 21 | 21 | 100.0% |
| CCT305 Systems & Network Security | 47 | 46 | 102.2% |
| CCT307 Applied Cryptography | 16 | 16 | 100.0% |
| CCT352 Malware Forensics | 0 | 18 | 0.0% |
| CCT394 Wireless And Email Security | 0 | 16 | 0.0% |
| CE100 Basics Of Civil Engineering | 306 | 306 | 100.0% |
| CE201 Mechanics Of Solids | 165 | 161 | 102.5% |
| CE202 Structural Analysis-I | 90 | 89 | 101.1% |
| CE203 Fluid Mechanics-I | 160 | 158 | 101.3% |
| CE204 Construction Technology | 62 | 62 | 100.0% |
| CE205 Engineering Geology | 113 | 111 | 101.8% |
| CE206 Fluid Mechanics Ii | 158 | 154 | 102.6% |
| CE207 Surveying | 157 | 149 | 105.4% |
| CE208 Geotechnical Engineering I | 162 | 153 | 105.9% |
| CE301 Design Of Concrete Structures I | 121 | 121 | 100.0% |
| CE302 Design Of Hydraulic Structures | 113 | 112 | 100.9% |
| CE303 Structural Analysis -Ii | 69 | 67 | 103.0% |
| CE304 Design Of Concrete Structures-Ii | 73 | 72 | 101.4% |
| CE305 Geotechnical Engineering-Ii | 184 | 183 | 100.5% |
| CE306 Computer Programming And Computational Techniques | 113 | 113 | 100.0% |
| CE307 Geomatics | 129 | 126 | 102.4% |
| CE308 Transportation Engineering-1 | 129 | 127 | 101.6% |
| CE309 Water Resources Engineering | 123 | 119 | 103.4% |
| CE352 Comprehensive Exam | 80 | 80 | 100.0% |
| CE361 Advanced Concrete Technology | 18 | 17 | 105.9% |
| CE362 Ground Improvement Techniques | 50 | 50 | 100.0% |
| CE365 Functional Design Of Buildings | 66 | 63 | 104.8% |
| CE366 Traffic Engineering And Management | 70 | 68 | 102.9% |
| CE371 Environment And Pollution | 76 | 76 | 100.0% |
| CE372 Engineering Hydrology | 21 | 21 | 100.0% |
| CE374 Ce 374 Air Quality Management | 26 | 26 | 100.0% |
| CE401 Design Of Steel Structures | 133 | 132 | 100.8% |
| CE402 Environmental Engineering-Ii | 97 | 92 | 105.4% |
| CE403 Structural Analysis-Iii | 117 | 115 | 101.7% |
| CE404 Civil Engineering Project Management | 107 | 103 | 103.9% |
| CE405 Environmental Engineering-I | 128 | 128 | 100.0% |
| CE407 Transportation Engineering-I | 135 | 134 | 100.7% |
| CE409 Quantity Surveying And Valuation | 120 | 109 | 110.1% |
| CE462 Town And Country Planning | 6 | 6 | 100.0% |
| CE465 Geo-Environmental Engineering | 71 | 71 | 100.0% |
| CE467 Highway Pavement Design | 17 | 17 | 100.0% |
| CE469 Environmental Impact Assessment | 53 | 51 | 103.9% |
| CE473 Advanced Computational Techniques And Optimization | 60 | 60 | 100.0% |
| CE474 Municipal Solid Waste Management | 63 | 57 | 110.5% |
| CE482 Environmental Impact Assessment | 245 | 245 | 100.0% |
| CE488 Disaster Management | 95 | 95 | 100.0% |
| CET201 Mechanics Of Solids | 170 | 168 | 101.2% |
| CET202 Engineering Geology | 202 | 192 | 105.2% |
| CET203 Fluid Mechanics And Hydraulics | 144 | 143 | 100.7% |
| CET204 Geotechnical Engineering-1 | 160 | 159 | 100.6% |
| CET205 Surveying & Geomatics | 138 | 138 | 100.0% |
| CET206 Transportation Engineering | 203 | 200 | 101.5% |
| CET294 Pavement Construction And Management | 15 | 15 | 100.0% |
| CET296 Geographical Information Systems | 40 | 43 | 93.0% |
| CET301 Structural Analysis-I | 134 | 130 | 103.1% |
| CET302 Structural Analysis-Ii | 70 | 67 | 104.5% |
| CET303 Design Of Concrete Structures | 168 | 167 | 100.6% |
| CET304 Environmental Engineering | 113 | 113 | 100.0% |
| CET305 Geotechnical Engineering-Ii | 184 | 182 | 101.1% |
| CET306 Design Of Hydraulic Structures | 103 | 102 | 101.0% |
| CET307 Hydrology & Water Resources Engineering | 155 | 149 | 104.0% |
| CET309 Construction Technology And Management | 149 | 149 | 100.0% |
| CET332 Traffic Engineering And Management | 11 | 51 | 21.6% |
| CET352 Advanced Concrete Technology | 85 | 85 | 100.0% |
| CET362 Environmental Impact Assessment | 96 | 96 | 100.0% |
| CET395 Transportation Systems Management | 0 | 25 | 0.0% |
| CET396 Earth And Earth Retaining Structures | 0 | 21 | 0.0% |
| CET401 Design Of Steel Structures | 103 | 102 | 101.0% |
| CET402 Quantity Surveying And Valuation | 90 | 84 | 107.1% |
| CET415 Environmental Impact Assessment | 143 | 139 | 102.9% |
| CET423 Ground Improvement Techniques | 166 | 162 | 102.5% |
| CET436 Transportation Planning | 0 | 19 | 0.0% |
| CET438 Airport | 0 | 20 | 0.0% |
| CET445 Natural Disasters And Mitigation | 94 | 90 | 104.4% |
| CET453 Construction Planning And Management | 54 | 54 | 100.0% |
| CET454 Construction Methods And Equipment | 0 | 13 | 0.0% |
| CET456 Repair And Rehabilitation Of Buildings | 88 | 84 | 104.8% |
| CET458 Sustainable Construction | 86 | 83 | 103.6% |
| CET464 Air Quality Management | 101 | 98 | 103.1% |
| CET468 Climate Change And Sustainability | 30 | 29 | 103.4% |
| CET476 Building Services | 0 | 21 | 0.0% |
| CET499 Environmental Pollution Control Techniques | 1 | 19 | 5.3% |
| CH307 Computer Programming In C++ | 12 | 12 | 100.0% |
| CH401 Transport Phenomena In Processes | 10 | 10 | 100.0% |
| CH403 Process Instrumentation | 10 | 10 | 100.0% |
| CH407 Biochemical Engineering | 9 | 9 | 100.0% |
| CH409 Organic Chemical Technology | 10 | 10 | 100.0% |
| CH467 Process Modeling And Simulation | 8 | 8 | 100.0% |
| CHT204 Heat Transfer Operations | 0 | 12 | 0.0% |
| CS100 Computer Programming | 246 | 240 | 102.5% |
| CS201 Discrete Computational Structures | 236 | 230 | 102.6% |
| CS202 Computer Organisation And Architecture(Cs | 124 | 115 | 107.8% |
| CS203 Switching Theory And Logic Design | 142 | 137 | 103.6% |
| CS204 Operating Systems(Cs) | 162 | 156 | 103.8% |
| CS205 Data Structures | 187 | 184 | 101.6% |
| CS206 Object Oriented Design And Programming(Cs) | 167 | 158 | 105.7% |
| CS207 Electronic Devices And Circuits | 152 | 151 | 100.7% |
| CS208 Principles Of Database Design(Cs | 206 | 194 | 106.2% |
| CS301 Theory Of Computation | 145 | 144 | 100.7% |
| CS302 Design And Analysis Of Algorithms | 124 | 117 | 106.0% |
| CS303 System Software | 151 | 148 | 102.0% |
| CS304 Compiler Design | 138 | 136 | 101.5% |
| CS305 Microprocessors And Microcontrollers | 135 | 132 | 102.3% |
| CS306 Computer Networks | 159 | 150 | 106.0% |
| CS307 Data Communication | 208 | 204 | 102.0% |
| CS308 Software Engineering And Project Management | 153 | 149 | 102.7% |
| CS309 Graph Theory And Combinatorics | 88 | 86 | 102.3% |
| CS352 Comprehensive Exam | 149 | 141 | 105.7% |
| CS361 Soft Computing | 178 | 172 | 103.5% |
| CS364 Mobile Computing | 90 | 86 | 104.7% |
| CS365 Cs 365 Optimization Techniqes | 77 | 75 | 102.7% |
| CS366 Natural Language Processing | 55 | 51 | 107.8% |
| CS367 Logic For Computer Science | 125 | 122 | 102.5% |
| CS368 Web Technologies | 161 | 154 | 104.5% |
| CS372 Cs 372 High Performance Computing | 17 | 17 | 100.0% |
| CS401 Computer Graphics | 221 | 212 | 104.2% |
| CS402 Data Mining And Warehousing | 165 | 156 | 105.8% |
| CS403 Programming Paradigms | 209 | 198 | 105.6% |
| CS404 Embedded Systems | 180 | 175 | 102.9% |
| CS405 Computer System Architecture | 211 | 206 | 102.4% |
| CS407 Distributed Computing | 209 | 199 | 105.0% |
| CS409 Cryptography And Network Security | 212 | 204 | 103.9% |
| CS463 Digital Image Processing | 44 | 39 | 112.8% |
| CS465 Bioinformatics | 168 | 163 | 103.1% |
| CS467 Machine Learning | 182 | 176 | 103.4% |
| CS468 Cloud Computing | 79 | 76 | 103.9% |
| CS472 Principles Of Information Security | 190 | 168 | 113.1% |
| CST201 Data Structures | 268 | 268 | 100.0% |
| CST202 Computerorganis Ation And Architecture | 180 | 180 | 100.0% |
| CST203 Logic System Design | 184 | 177 | 104.0% |
| CST204 Database Management Systems | 175 | 175 | 100.0% |
| CST205 Objectoriented Programming Using Java | 167 | 167 | 100.0% |
| CST206 Operating Systems | 159 | 159 | 100.0% |
| CST281 Object Oriented Programming | 84 | 128 | 65.6% |
| CST282 Programming Methodologies | 0 | 35 | 0.0% |
| CST283 Python For Machine Learning | 62 | 95 | 65.3% |
| CST284 Mathematics For Machine Learning | 70 | 168 | 41.7% |
| CST285 Data Communication | 4 | 23 | 17.4% |
| CST292 Number Theory | 58 | 67 | 86.6% |
| CST294 Computational Fundamentals For Machine Learning | 36 | 51 | 70.6% |
| CST301 Formal Languages And Automata Theory | 128 | 126 | 101.6% |
| CST302 Compiler Design | 124 | 121 | 102.5% |
| CST303 Computer Networks | 164 | 163 | 100.6% |
| CST304 Computer Graphics And Image Processing | 123 | 123 | 100.0% |
| CST305 System Software | 133 | 133 | 100.0% |
| CST306 Algorithm Analysis And Design | 108 | 107 | 100.9% |
| CST307 Microprocessors And Microcontrollers | 159 | 158 | 100.6% |
| CST309 M A N A G E M E N T O F Software Systems | 149 | 148 | 100.7% |
| CST362 Programming In Python | 184 | 176 | 104.5% |
| CST372 Data And Computer Communication | 19 | 19 | 100.0% |
| CST381 Concepts In Software Engineering | 33 | 33 | 100.0% |
| CST382 Introduction To Software Testing | 47 | 46 | 102.2% |
| CST393 Cryptographic Algorithms | 75 | 75 | 100.0% |
| CST394 Network Security | 47 | 46 | 102.2% |
| CST395 Neural Networks And Deep Learning | 27 | 28 | 96.4% |
| CST396 Advanced Topics In Machine Learning | 32 | 32 | 100.0% |
| CST401 Artificial Intelligence | 178 | 173 | 102.9% |
| CST402 Distributed Computing | 114 | 111 | 102.7% |
| CST413 Machine Learning | 316 | 312 | 101.3% |
| CST423 Cloud Computing | 102 | 100 | 102.0% |
| CST426 Clientserver Architecture | 13 | 13 | 100.0% |
| CST428 Blockchain Technologies | 34 | 32 | 106.2% |
| CST433 Security In Computing | 114 | 111 | 102.7% |
| CST438 Image Processing Technique | 78 | 76 | 102.6% |
| CST444 Soft Computing | 98 | 98 | 100.0% |
| CST454 Fuzzy Set Theory And Applications | 96 | 94 | 102.1% |
| CST458 Software Testing | 130 | 130 | 100.0% |
| CST463 Web Programming | 143 | 141 | 101.4% |
| CST464 Embedded Systems | 96 | 97 | 99.0% |
| CST466 Data Mining | 79 | 79 | 100.0% |
| CST468 Bioinformatics | 32 | 32 | 100.0% |
| CST473 Natural Language Processing | 96 | 92 | 104.3% |
| CST476 Mobile Computing | 136 | 134 | 101.5% |
| CY100 Cy 100 Engineering Chemistry | 240 | 690 | 34.8% |
| CYT100 Engineering Chemistry | 1344 | 1337 | 100.5% |
| EC100 Basics Of Electronics Engineering | 0 | 456 | 0.0% |
| EC201 Network Theory | 135 | 130 | 103.8% |
| EC202 Signals & Systems | 151 | 149 | 101.3% |
| EC203 Solid State Devices | 166 | 164 | 101.2% |
| EC204 Analog Integrated Circuits(Ae | 93 | 90 | 103.3% |
| EC205 Electronic Circuits(Ec | 107 | 105 | 101.9% |
| EC206 Computer Organisation | 111 | 111 | 100.0% |
| EC207 Logic Circuit Design | 147 | 147 | 100.0% |
| EC208 Analog Communication Engineering | 94 | 92 | 102.2% |
| EC209 Analog Electronics(Mc) | 296 | 286 | 103.5% |
| EC212 Linear Integrated Circuits And Digital Electronics(Mc) | 188 | 176 | 106.8% |
| EC301 Digital Signal Processing | 153 | 152 | 100.7% |
| EC302 Digital Communication | 104 | 97 | 107.2% |
| EC303 Applied Electromagnetic Theory | 131 | 124 | 105.6% |
| EC304 Vlsi | 112 | 111 | 100.9% |
| EC305 Microprocessors & Microcontrollers | 149 | 146 | 102.1% |
| EC306 Antenna & Wave Propagation | 85 | 83 | 102.4% |
| EC307 Power Electronics & Instrumentation | 155 | 155 | 100.0% |
| EC308 Embedded Systems | 123 | 123 | 100.0% |
| EC312 Object Oriented Programmimng | 130 | 127 | 102.4% |
| EC352 Comprehensive Exam | 40 | 77 | 51.9% |
| EC360 Soft Computing | 34 | 34 | 100.0% |
| EC361 Digital System Design | 32 | 31 | 103.2% |
| EC363 Optimization Techniques | 107 | 102 | 104.9% |
| EC365 Biomedical Engineering | 129 | 128 | 100.8% |
| EC366 Real Time Operating Systems | 5 | 5 | 100.0% |
| EC368 Robotics | 85 | 83 | 102.4% |
| EC370 Digital Image Processing | 137 | 134 | 102.2% |
| EC401 Information Theory & Coding | 204 | 199 | 102.5% |
| EC402 Nanoelectronics | 60 | 57 | 105.3% |
| EC403 Microwave & Radar Engineering | 170 | 168 | 101.2% |
| EC404 Advanced Communication Systems | 97 | 95 | 102.1% |
| EC405 Optical Communication | 144 | 135 | 106.7% |
| EC407 Computer Communication | 73 | 72 | 101.4% |
| EC409 Control Systems | 113 | 112 | 100.9% |
| EC461 Microwave Devices And Circuits | 83 | 83 | 100.0% |
| EC462 Mixed Signal Circuit Design | 32 | 32 | 100.0% |
| EC463 Speech And Audio Signal Processing | 4 | 4 | 100.0% |
| EC467 Pattern Recognition | 12 | 12 | 100.0% |
| EC468 Secure Communication | 72 | 70 | 102.9% |
| EC469 Opto Electronic Devices | 92 | 92 | 100.0% |
| EC482 Biomedical Engineering | 65 | 65 | 100.0% |
| ECT201 Solid State Devices | 308 | 302 | 102.0% |
| ECT202 Analog Circuits | 206 | 199 | 103.5% |
| ECT203 Logic Circuit Design | 276 | 274 | 100.7% |
| ECT204 Signals And Systems | 195 | 194 | 100.5% |
| ECT205 Network Theory | 272 | 272 | 100.0% |
| ECT206 Computer Architecture And Microcontrollers | 191 | 191 | 100.0% |
| ECT281 Electronic Circuits | 20 | 22 | 90.9% |
| ECT282 Microcontrollers | 6 | 7 | 85.7% |
| ECT283 Analog Communication | 12 | 11 | 109.1% |
| ECT284 Digital Communication | 22 | 25 | 88.0% |
| ECT292 Nanoelectronics | 66 | 66 | 100.0% |
| ECT294 Stochastic Processes For Communication | 9 | 11 | 81.8% |
| ECT301 Linear Integrated Circuits | 187 | 185 | 101.1% |
| ECT302 Electromagnetics | 155 | 154 | 100.6% |
| ECT303 Digital Signal Processing | 202 | 197 | 102.5% |
| ECT304 Vlsi Circuit Design | 142 | 140 | 101.4% |
| ECT305 Analog And Digital Communication | 280 | 274 | 102.2% |
| ECT306 Information Theory And Coding | 189 | 176 | 107.4% |
| ECT307 Control Systems | 115 | 115 | 100.0% |
| ECT312 Digital System Design | 44 | 43 | 102.3% |
| ECT322 Power Electronics | 127 | 126 | 100.8% |
| ECT342 Embedded Systems | 10 | 10 | 100.0% |
| ECT352 Digital Image Processing | 157 | 156 | 100.6% |
| ECT393 Fpga Based System Design | 23 | 25 | 92.0% |
| ECT401 Microwaves And Antennas | 177 | 173 | 102.3% |
| ECT402 Wireless Communicaton | 101 | 101 | 100.0% |
| ECT413 Optical Fiber Communication | 65 | 64 | 101.6% |
| ECT414 Biomedical Engineering | 70 | 68 | 102.9% |
| ECT423 Computer Networks | 21 | 23 | 91.3% |
| ECT434 Secure Communication | 33 | 33 | 100.0% |
| ECT443 Instrumentation | 73 | 71 | 102.8% |
| ECT456 Speech And Audio Processing | 84 | 83 | 101.2% |
| ECT458 Internet Of Things | 22 | 22 | 100.0% |
| ECT468 Renewable Energy Systems | 112 | 111 | 100.9% |
| EE100 Ee 100 Basics Of Electrical Engineering | 240 | 426 | 56.3% |
| EE201 Circuits And Networks | 106 | 103 | 102.9% |
| EE202 Synchronous And Induction Machines | 100 | 99 | 101.0% |
| EE203 Analog Electronic Circuits | 182 | 181 | 100.6% |
| EE204 Digital Electronics And Logic Design | 92 | 89 | 103.4% |
| EE205 Dc Machines And Transformers | 141 | 138 | 102.2% |
| EE206 Material Science | 122 | 114 | 107.0% |
| EE207 Computer Programming | 184 | 176 | 104.5% |
| EE208 Measurements And Instrumentation | 111 | 108 | 102.8% |
| EE209 Electrical Technology | 154 | 146 | 105.5% |
| EE301 Power Generation | 188 | 186 | 101.1% |
| EE302 Electromagnetics | 129 | 125 | 103.2% |
| EE303 Linear Control Systems | 126 | 123 | 102.4% |
| EE304 Advanced Control Theory | 91 | 90 | 101.1% |
| EE305 Power Electronics | 212 | 208 | 101.9% |
| EE306 Power System Analysis | 128 | 124 | 103.2% |
| EE307 Signal And Systems | 147 | 144 | 102.1% |
| EE308 Electric Drives | 172 | 169 | 101.8% |
| EE309 Microprocessor And Embedded Systems | 141 | 137 | 102.9% |
| EE311 Electrical Drives & Control For Automation | 362 | 362 | 100.0% |
| EE352 Comprehensive Exam | 96 | 96 | 100.0% |
| EE365 Digital System Design | 29 | 28 | 103.6% |
| EE366 Illumination Technology | 119 | 118 | 100.8% |
| EE367 New And Renewable Sources Of Energy | 117 | 115 | 101.7% |
| EE369 High Voltage Engineering | 91 | 85 | 107.1% |
| EE372 Biomedical Instrumentation | 184 | 178 | 103.4% |
| EE401 Electronic Communication | 210 | 205 | 102.4% |
| EE402 Special Electrical Machines | 119 | 116 | 102.6% |
| EE403 Distributed Generation And Smart Grids | 109 | 107 | 101.9% |
| EE404 Industrial Instrumentation And Automation | 133 | 127 | 104.7% |
| EE405 Electrical System Design | 135 | 131 | 103.1% |
| EE407 Digital Signal Processing | 149 | 142 | 104.9% |
| EE409 Electrical Machine Design | 143 | 135 | 105.9% |
| EE465 Power Quality | 142 | 137 | 103.6% |
| EE469 Electric And Hybrid Vehicles | 139 | 136 | 102.2% |
| EE474 Energy Management And Auditing | 87 | 80 | 108.7% |
| EET201 Circuits And Networks | 184 | 183 | 100.5% |
| EET202 Dc Machines And Transformers | 184 | 182 | 101.1% |
| EET203 Measurements And Instrumentation | 135 | 135 | 100.0% |
| EET204 Electromagnetic Theory | 184 | 181 | 101.7% |
| EET205 Analog Electronics | 156 | 154 | 101.3% |
| EET206 Digital Electronics | 143 | 136 | 105.1% |
| EET283 Introduction To Power Engineering | 34 | 38 | 89.5% |
| EET284 Energy Systems | 46 | 48 | 95.8% |
| EET292 Network Analysis And Synthesis | 24 | 75 | 32.0% |
| EET301 Power Systems I | 185 | 183 | 101.1% |
| EET302 Linear Control Systems | 131 | 128 | 102.3% |
| EET303 Microprocessors And Microcontrollers | 184 | 184 | 100.0% |
| EET304 Power Systems Ii | 140 | 139 | 100.7% |
| EET305 Signals And Systems | 153 | 153 | 100.0% |
| EET306 Power Electronics | 152 | 151 | 100.7% |
| EET307 Synchronous And Induction Machine | 139 | 133 | 104.5% |
| EET312 Biomedical Instrumentation | 127 | 124 | 102.4% |
| EET322 Renewable Energy Systems | 75 | 75 | 100.0% |
| EET352 Object Oriented Programming | 12 | 12 | 100.0% |
| EET396 Analysis Of Power Electronic Circuits | 22 | 22 | 100.0% |
| EET401 Advanced Control Systems | 189 | 187 | 101.1% |
| EET402 Electrical System Design And Estimation | 96 | 94 | 102.1% |
| EET413 Electric Drives | 80 | 79 | 101.3% |
| EET418 Electric And Hybrid Vehicles | 64 | 61 | 104.9% |
| EET418042502 Electric And Hybrid Vehicles | 18 | 18 | 100.0% |
| EET424 Energy Management | 99 | 97 | 102.1% |
| EET425 Energy Management | 24 | 24 | 100.0% |
| EET426 Special Electric Machines | 82 | 80 | 102.5% |
| EET463 Illumination Technology | 130 | 129 | 100.8% |
| EST100 Engineering Mechanics | 675 | 675 | 100.0% |
| EST102 Programming In C | 232 | 236 | 98.3% |
| EST103 Basics Of Electrical And Electronics Engineering | 14 | 15 | 93.3% |
| EST120 Basics Of Civil & Mechanical Engineering | 936 | 936 | 100.0% |
| EST130 Basics Of Electrical & Electronics Engineering | 710 | 710 | 100.0% |
| EST200 Design & Engineering | 1897 | 1869 | 101.5% |
| GAEST305 Digital Electronics And Logic Design | 13 | 13 | 100.0% |
| GAMAT101 Mathematics For Information Science-I | 0 | 30 | 0.0% |
| GAMAT201 Mathematics For Information Science -2 | 4 | 6 | 66.7% |
| GAMAT301 Mathematics For Information Science-3 | 9 | 9 | 100.0% |
| GAPHT121 Physics For Information Science | 0 | 58 | 0.0% |
| GBEST213 Engineering Mechanics | 0 | 11 | 0.0% |
| GBPHT121 Physics For Electrical Science | 0 | 7 | 0.0% |
| GCCYT122 Chemistry For Physicsl Science | 0 | 24 | 0.0% |
| GCEST103 Engineering Mechanics | 0 | 22 | 0.0% |
| GNEST305 Introduction To Artificial Intelligence And Data Science | 31 | 31 | 100.0% |
| GXCYT122 Chemistry For Information Science And Electrical Science | 0 | 60 | 0.0% |
| GXEST203 Foundation Of Computing From Hardware Essentials To Web Design | 0 | 17 | 0.0% |
| GXEST204 Programming In C | 0 | 19 | 0.0% |
| GYMAT101 Mathematics For Electrical Science And Physical Science-I | 0 | 22 | 0.0% |
| GYMAT201 Mathematics For Electrical Science And Physical Science-2 | 0 | 11 | 0.0% |
| GYMAT301 Mathematics For Electrical Science And Physical Science-3 | 7 | 6 | 116.7% |
| GZPHT121 Physics For Physical Science And Life Science | 0 | 9 | 0.0% |
| HS200 Business Economics | 1550 | 1440 | 107.6% |
| HS210 Life Skills | 240 | 240 | 100.0% |
| HS300 Principles Of Management | 918 | 900 | 102.0% |
| HUN101 Life Skills | 203 | 203 | 100.0% |
| HUN102 Professional Communication | 66 | 96 | 68.8% |
| HUT200 Professional Ethics | 1365 | 1302 | 104.8% |
| HUT300 Industrial Economics & Foreign Trade | 1304 | 1264 | 103.2% |
| HUT310 Management For Engineers | 828 | 780 | 106.2% |
| IC302 Control Engineering - Ii | 13 | 13 | 100.0% |
| IC304 Discrete Time Signsl Processing | 5 | 5 | 100.0% |
| IC306 Industrial Instrumentation-Ii | 7 | 7 | 100.0% |
| IC308 Process Control Instrumentation | 14 | 14 | 100.0% |
| IC352 Comprehensive Exam | 44 | 44 | 100.0% |
| IC364 Total Quality Management | 7 | 7 | 100.0% |
| IC401 Industrial Process Control | 14 | 14 | 100.0% |
| IC403 Process Automation | 1 | 1 | 100.0% |
| IC405 Communication Engineering | 11 | 11 | 100.0% |
| IC407 Biomedical Instrumentation | 10 | 10 | 100.0% |
| IC409 Analytical Instruments | 13 | 13 | 100.0% |
| IC463 Aerospace Engineering And Navigation Instrumentation | 13 | 13 | 100.0% |
| ICT281 Introduction To Sensors And Transducers | 8 | 10 | 80.0% |
| IE306 Supply Chain And Logistics Management | 53 | 47 | 112.8% |
| ITT202 Principles Of Object Oriented Techniques | 26 | 26 | 100.0% |
| ITT203 Digital System Design | 21 | 22 | 95.5% |
| ITT204 Computer Organization | 22 | 28 | 78.6% |
| ITT206 Database Management Systems | 16 | 17 | 94.1% |
| MA101 Calculus | 36 | 36 | 100.0% |
| MA102 Differential Equations | 96 | 414 | 23.2% |
| MA201 Linear Algebra And Complex Analysis | 588 | 564 | 104.3% |
| MA202 Probability Distributions | 1183 | 1141 | 103.7% |
| MA204 Probability | 652 | 636 | 102.5% |
| MA205 Probability | 13 | 13 | 100.0% |
| MAT101 Linear Algebra And Calculus | 784 | 784 | 100.0% |
| MAT102 Vectorcalculus , Differential Equations And Transforms | 305 | 305 | 100.0% |
| MAT201 Partial Differential Equations And Complex Analysis | 420 | 412 | 101.9% |
| MAT202 Probability | 495 | 480 | 103.1% |
| MAT203 Discrete Mathematical Structures | 340 | 328 | 103.7% |
| MAT204 Probability | 728 | 712 | 102.2% |
| MAT206 Graph Theory | 596 | 596 | 100.0% |
| MAT208 Probability | 13 | 17 | 76.5% |
| MAT236 Mathematics For Artificial Intelligence | 142 | 137 | 103.6% |
| MAT256 Probability And Statistical Modelling | 410 | 364 | 112.6% |
| MAT266 Mathematical Foundations For Security Systems | 3 | 3 | 100.0% |
| MAT382 Algebra And Number Theory | 10 | 11 | 90.9% |
| MCN201 Sustainable Engineering | 532 | 492 | 108.1% |
| MCN202 Constitution Of India | 483 | 474 | 101.9% |
| MCN301 Disaster Management | 408 | 408 | 100.0% |
| MCN401 Industrial Safety Engineering | 138 | 135 | 102.2% |
| ME100 Basics Of Mechanical Engineering | 0 | 228 | 0.0% |
| ME200 Fluid Mechanics And Machinery | 282 | 266 | 106.0% |
| ME201 Mechanics Of Solids(Me | 119 | 119 | 100.0% |
| ME202 Advanced Mechanics Of Solids | 106 | 97 | 109.3% |
| ME203 Mechanics Of Fluids | 126 | 121 | 104.1% |
| ME204 Thermal Engineering | 130 | 127 | 102.4% |
| ME205 Thermodynamics | 140 | 140 | 100.0% |
| ME206 Fluid Machinery(Me) | 161 | 150 | 107.3% |
| ME210 Metallurgy And Materials Engineering | 356 | 346 | 102.9% |
| ME211 Mechanics Of Solids And Mechanics Of Machines | 8 | 7 | 114.3% |
| ME220 Manufacturing Technology | 328 | 320 | 102.5% |
| ME301 Mechanics Of Machinery | 228 | 226 | 100.9% |
| ME302 Heat And Mass Transfer | 100 | 100 | 100.0% |
| ME303 Machine Tools And Signal Manufacturing | 142 | 142 | 100.0% |
| ME304 Dynamics Of Machinery | 131 | 126 | 104.0% |
| ME305 Computer Programming & Numerical Methods | 83 | 82 | 101.2% |
| ME306 Advanced Manufacturing Technology | 57 | 57 | 100.0% |
| ME308 Computer Aided Design And Analysis | 158 | 154 | 102.6% |
| ME312 Metrology And Instrumentation | 146 | 145 | 100.7% |
| ME352 Comprehensive Exam | 40 | 120 | 33.3% |
| ME366 Advanced Metal Joining Technology | 72 | 72 | 100.0% |
| ME367 Non-Destructive Testing | 108 | 105 | 102.9% |
| ME368 Me 368 Marketing Management | 31 | 31 | 100.0% |
| ME369 Tribology | 64 | 59 | 108.5% |
| ME372 Me 372 Operations Research | 0 | 29 | 0.0% |
| ME376 Maintenance Engineering | 60 | 60 | 100.0% |
| ME401 Design Of Machine Elements-I | 136 | 131 | 103.8% |
| ME402 Design Of Machine Elements-Ii | 80 | 76 | 105.3% |
| ME403 Advanced Energy Engineering | 59 | 59 | 100.0% |
| ME404 Industrial Engineering | 126 | 123 | 102.4% |
| ME405 Refrigeration And Air Conditioning | 229 | 223 | 102.7% |
| ME407 Mechatronics | 72 | 72 | 100.0% |
| ME409 Compressible Fluid Flow | 149 | 146 | 102.1% |
| ME462 Propulsion Engineering | 9 | 9 | 100.0% |
| ME463 Automobile Engineering | 133 | 132 | 100.8% |
| ME467 Cryogenic Engineering | 9 | 9 | 100.0% |
| ME476 Material Handling & Facilities Planning | 101 | 93 | 108.6% |
| MET201 Mechanics Of Solids | 172 | 166 | 103.6% |
| MET202 Engineering Thermodynamics | 175 | 172 | 101.7% |
| MET203 Mechanics Of Fluids | 120 | 120 | 100.0% |
| MET204 Manufacturing Process | 176 | 169 | 104.1% |
| MET205 Metallurgy And Material Science | 180 | 176 | 102.3% |
| MET206 Fluid Machinery | 165 | 165 | 100.0% |
| MET285 Material Science And Technology (Minor) | 6 | 7 | 85.7% |
| MET296 Materials In Manufacturing | 45 | 47 | 95.7% |
| MET301 Mechanics Of Machinery | 156 | 152 | 102.6% |
| MET302 Heat And Mass Transfer | 118 | 117 | 100.9% |
| MET303 Thermal Engineering | 192 | 193 | 99.5% |
| MET304 Dynamics And Design Of Machinery | 119 | 118 | 100.8% |
| MET305 Industrial & Systems Engineering | 152 | 150 | 101.3% |
| MET306 Advanced Manufacturing Engineering | 132 | 130 | 101.5% |
| MET307 Machine Tools And Metrology | 149 | 145 | 102.8% |
| MET312 Non Destructive Testing | 134 | 131 | 102.3% |
| MET352 Automobile Engineering | 65 | 65 | 100.0% |
| MET372 Advanced Metal Joining Techniques | 163 | 159 | 102.5% |
| MET397 Fluid Power Automation | 30 | 31 | 96.8% |
| MET398 Advanced Numerical Controlled Machining | 19 | 20 | 95.0% |
| MET401 Design Of Machine Elements | 96 | 97 | 99.0% |
| MET402 Mechatronics | 112 | 109 | 102.8% |
| MET413 Advanced Methods In Nondestructive Testing | 145 | 142 | 102.1% |
| MET414 Quality Management | 83 | 83 | 100.0% |
| MET416 Composite Materials | 42 | 42 | 100.0% |
| MET445 Renewable Energy Engineering | 158 | 154 | 102.6% |
| MET458 Advanced Energy Engineering | 40 | 44 | 90.9% |
| MET463 Operations Management | 157 | 146 | 107.5% |
| MET464 Micro And Nano Manufacturing | 48 | 48 | 100.0% |
| MET466 Technology Management | 69 | 68 | 101.5% |
| MET468 Additive Manufacturing | 48 | 46 | 104.3% |
| MET478 Power Plant Engineering | 46 | 45 | 102.2% |
| MP469 Industrial Psychology And Organizational Behaviour | 384 | 384 | 100.0% |
| MR201 C Programming | 80 | 72 | 111.1% |
| MR202 Sensors And Actuators(Mc) | 89 | 81 | 109.9% |
| MR205 Science Of Measurement | 117 | 110 | 106.4% |
| MR301 Linear Control Systems | 66 | 60 | 110.0% |
| MR302 Robotics Engineering | 17 | 17 | 100.0% |
| MR303 Microprocessor And Microcontrollers | 77 | 74 | 104.1% |
| MR304 Digital Image Processing And Machine Vision | 50 | 44 | 113.6% |
| MR305 Plc And Data Acquisition Systems | 80 | 68 | 117.6% |
| MR306 Mechanics Of Solids | 41 | 41 | 100.0% |
| MR307 Thermodynamics | 80 | 67 | 119.4% |
| MR308 Digital Manufacturing | 18 | 16 | 112.5% |
| MR352 Comprehensive Exam | 14 | 14 | 100.0% |
| MR362 Digital Signal Processing | 8 | 8 | 100.0% |
| MR363 Object Oriented Programming | 105 | 98 | 107.1% |
| MR364 Energy Engineering And Management | 20 | 20 | 100.0% |
| MR401 Advanced Automation Systems | 71 | 68 | 104.4% |
| MR402 Soft Computing Techniques | 69 | 67 | 103.0% |
| MR403 Nanotechnology | 96 | 91 | 105.5% |
| MR404 Power Electronics And Drives | 52 | 47 | 110.6% |
| MR405 Embedded Systems | 61 | 59 | 103.4% |
| MR407 Autotronics | 30 | 29 | 103.4% |
| MR409 Micro Electro Mechanical Systems | 46 | 39 | 117.9% |
| MR463 Bio Mechatronics | 10 | 10 | 100.0% |
| MR465 Entrepreneurship | 60 | 58 | 103.4% |
| MR468 Research Methodology | 36 | 34 | 105.9% |
| MR469 Industrial Psychology And Organisational Behaviour | 14 | 14 | 100.0% |
| MRT201 Electrical Machines & Drives | 160 | 159 | 100.6% |
| MRT202 Thermodynamics | 175 | 169 | 103.6% |
| MRT203 Analog And Digital Electronics | 142 | 136 | 104.4% |
| MRT204 Sensors And Actuators | 166 | 159 | 104.4% |
| MRT205 Mechanics Of Solids | 183 | 181 | 101.1% |
| MRT206 Microprocessor And Embedded Systems | 195 | 191 | 102.1% |
| MRT281 Introduction To Sensors And Actuators | 40 | 55 | 72.7% |
| MRT282 Fundamentals Of Analog And Digital Electronics | 40 | 46 | 87.0% |
| MRT292 Micro Mechatronic Systems | 20 | 21 | 95.2% |
| MRT294 Industrial Automation | 27 | 28 | 96.4% |
| MRT301 Introduction To Robotics | 26 | 25 | 104.0% |
| MRT302 Robotics & Automation | 94 | 89 | 105.6% |
| MRT303 Linear Control Systems | 180 | 172 | 104.7% |
| MRT304 Digital Image Processing & Machine Vision | 114 | 109 | 104.6% |
| MRT305 Plc & Data Acquisition Systems | 157 | 154 | 101.9% |
| MRT306 Industrial Hydraulics & Pneumatics | 148 | 144 | 102.8% |
| MRT307 Soft Computing Techniques | 113 | 110 | 102.7% |
| MRT312 Object Oriented Programming | 0 | 20 | 0.0% |
| MRT322 Biomedical Instrumentation | 78 | 77 | 101.3% |
| MRT342 Automobile Engineering | 55 | 54 | 101.9% |
| MRT393 Drives And Control System For Automation | 26 | 28 | 92.9% |
| MRT395 Advanced Control Systems | 24 | 35 | 68.6% |
| MRT396 Advanced Computer Concept For Automation | 0 | 10 | 0.0% |
| MRT401 Advanced Automation Systems | 94 | 93 | 101.1% |
| MRT402 Autotronics | 55 | 53 | 103.8% |
| MRT414 Iot And Applications | 7 | 12 | 58.3% |
| MRT428 Bio Mechatronics | 36 | 36 | 100.0% |
| MRT433 Renewable Energy | 83 | 82 | 101.2% |
| MRT434 Special Electrical Machines And Application | 43 | 43 | 100.0% |
| MRT453 Entrepreneurship | 26 | 23 | 113.0% |
| MRT456 Ergonomics | 33 | 33 | 100.0% |
| PBADT304 Introduction To Data Science | 9 | 9 | 100.0% |
| PBCCT304 Basic Concepts In Computer Networks | 10 | 9 | 111.1% |
| PBCET304 Surveying & Geomatics | 28 | 26 | 107.7% |
| PBCST304 Object Oriented Programming | 14 | 14 | 100.0% |
| PBECT304 Logic Circuit Design | 17 | 17 | 100.0% |
| PBEET304 Analog Electronics | 17 | 16 | 106.2% |
| PBMET304 Manufacturing Processes | 22 | 22 | 100.0% |
| PCAIT302 Foundations Of Artificial Intelligence | 18 | 17 | 105.9% |
| PCCET205 Mechanics Of Solids | 0 | 20 | 0.0% |
| PCCET302 Fluid Mechanics | 30 | 30 | 100.0% |
| PCCET303 Structural Analysis-1 | 25 | 24 | 104.2% |
| PCCST205 Discrete Mathematics | 0 | 25 | 0.0% |
| PCCST302 Theory Of Computation | 11 | 10 | 110.0% |
| PCCST303 Data Structures And Algorithms | 15 | 14 | 107.1% |
| PCECT205 Network Theory | 0 | 22 | 0.0% |
| PCECT302 Solid State Devices | 29 | 28 | 103.6% |
| PCECT303 Analog Circuits | 33 | 33 | 100.0% |
| PCEET205 Measurements And Instrumentation | 0 | 21 | 0.0% |
| PCEET302 Circuits & Networks | 38 | 38 | 100.0% |
| PCEET303 Dc Machines & Transformers | 37 | 37 | 100.0% |
| PCMET205 Material Science And Engineering | 1 | 22 | 4.5% |
| PCMRT205 Transducers & Measurements | 0 | 8 | 0.0% |
| PCMRT302 Electrical Machines & Drives | 8 | 8 | 100.0% |
| PCMRT303 Mechanics Of Solids | 10 | 10 | 100.0% |
| PH100 Engineering Physics | 0 | 210 | 0.0% |
| PHT100 Engineering Physics A | 1074 | 1074 | 100.0% |
| PHT110 Engineering Physics B | 231 | 285 | 81.1% |
| RAT201 Processing And Properties Of Materials | 142 | 133 | 106.8% |
| RAT202 Kinematics And Dynamics Of Mechanisms | 108 | 105 | 102.9% |
| RAT203 Electronic Devices And Circuits | 113 | 111 | 101.8% |
| RAT204 Manufacturing Processes | 70 | 68 | 102.9% |
| RAT205 Digital Electronics | 145 | 141 | 102.8% |
| RAT206 Microcontrollers And Embedded Systems | 171 | 159 | 107.5% |
| RAT281 Basics Of Robotics | 84 | 85 | 98.8% |
| RAT282 Introduction To Industrial Automation | 40 | 53 | 75.5% |
| RAT292 Sensors And Actuators For Robots | 16 | 16 | 100.0% |
| RAT301 Introduction To Robotics | 139 | 138 | 100.7% |
| RAT302 Design Of Machine Elements | 82 | 82 | 100.0% |
| RAT303 Solid Mechanics | 155 | 152 | 102.0% |
| RAT304 Electric Drives And Control | 73 | 72 | 101.4% |
| RAT305 Industrial Automation | 98 | 97 | 101.0% |
| RAT306 Signals And Systems | 94 | 91 | 103.3% |
| RAT307 Control Systems | 96 | 96 | 100.0% |
| RAT312 Sensors And Transducers | 72 | 66 | 109.1% |
| RAT342 Mechanical Measurements And Metrology | 76 | 74 | 102.7% |
| RAT393 Plc And Scada | 10 | 12 | 83.3% |
| RAT401 Algorithms And Data Structures | 122 | 119 | 102.5% |
| RAT402 Ai And Machine Learning | 25 | 23 | 108.7% |
| RAT416 Design Of Manufacturing And Assembly | 0 | 10 | 0.0% |
| RAT418 Mechatronic System Design | 35 | 34 | 102.9% |
| RAT423 Plc And Distributed Control Systems | 29 | 29 | 100.0% |
| RAT433 Theory Of Elasticity | 26 | 27 | 96.3% |
| RAT454 Cnc Machines | 12 | 12 | 100.0% |
| RAT473 Fundamentals Of Momentum | 19 | 19 | 100.0% |
| UCEST105 Algorithmic Thinking With Python | 0 | 29 | 0.0% |
| UCEST206 Engineering Entrepreneurship & Ipr | 0 | 5 | 0.0% |
| UCHUT346 Economics For Engineers | 6 | 6 | 100.0% |
| UCHUT347 Engineering Ethics And Sustainable Development | 25 | 25 | 100.0% |

## Paper coverage

| Paper | Answered | Eligible | Coverage |
|---|---|---|---|
| 221ECE050 · February 2023 (Regular) | 0 | 4 | 0.0% |
| 221ECE050 · January 2024 (Regular) | 0 | 6 | 0.0% |
| 221ECE056 · December 2023 (Regular) | 0 | 9 | 0.0% |
| 221ECE056 · February 2023 (Regular) | 0 | 5 | 0.0% |
| 221ECS002 · December 2023 (Regular) | 0 | 4 | 0.0% |
| 221ECS002 · March 2023 (Regular) | 0 | 7 | 0.0% |
| 221ECS006 · January 2024 (Regular) | 0 | 8 | 0.0% |
| 221ECS006 · March 2023 (Regular) | 5 | 6 | 83.3% |
| 221EME036 · December 2023 (Regular) | 0 | 8 | 0.0% |
| 221EME036 · March 2023 (Regular) | 1 | 5 | 20.0% |
| 221EME042 · December 2023 (Regular) | 11 | 12 | 91.7% |
| 221EME043 · February 2023 (Regular) | 7 | 7 | 100.0% |
| 221EME044 · February 2023 (Regular) | 1 | 4 | 25.0% |
| 221TCE004 · May 2025 (Regular) | 0 | 5 | 0.0% |
| 221TCE009 · December 2022 (Regular) | 8 | 8 | 100.0% |
| 221TCE009 · December 2023 (Regular) | 9 | 9 | 100.0% |
| 221TCE010 · August 2025 (Regular) | 0 | 5 | 0.0% |
| 221TCE010 · December 2022 (Regular) | 0 | 6 | 0.0% |
| 221TCE010 · December 2023 (Regular) | 0 | 1 | 0.0% |
| 221TCE100 · August 2025 (Regular) | 0 | 17 | 0.0% |
| 221TCE100 · December 2022 (Regular) | 0 | 10 | 0.0% |
| 221TCE100 · December 2023 (Regular) | 0 | 8 | 0.0% |
| 221TCS001 · December 2022 (Regular) | 8 | 14 | 57.1% |
| 221TCS001 · December 2023 (Regular) | 13 | 16 | 81.2% |
| 221TCS002 · December 2022 (Regular) | 0 | 14 | 0.0% |
| 221TCS002 · December 2023 (Regular) | 0 | 7 | 0.0% |
| 221TCS100 · December 2022 (Regular) | 6 | 13 | 46.2% |
| 221TCS100 · December 2023 (Regular) | 7 | 8 | 87.5% |
| 221TME007 · December 2023 (Regular) | 5 | 6 | 83.3% |
| 221TME007 · Decembet 2022 (Regular) | 6 | 10 | 60.0% |
| 221TME008 · December 2022 (Regular) | 9 | 10 | 90.0% |
| 221TME008 · December 2024 (Regular) | 9 | 10 | 90.0% |
| 221TME100 · December 2022 (Regular) | 0 | 9 | 0.0% |
| 221TME100 · December 2023 (Regular) | 1 | 14 | 7.1% |
| ADT301 · December 2022 (Regular) | 17 | 17 | 100.0% |
| ADT301 · December 2023 (Regular) | 20 | 20 | 100.0% |
| ADT301 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| ADT301 · June 2026 (Supplementary) | 30 | 27 | 111.1% |
| ADT301 · May 2025 (Supplementary) | 30 | 27 | 111.1% |
| ADT301 · November 2024 (Regular) | 24 | 24 | 100.0% |
| ADT302 · December 2025 (Supplementary) | 30 | 28 | 107.1% |
| ADT302 · June 2023 (Regular) | 16 | 16 | 100.0% |
| ADT302 · May 2024 (Regular) | 23 | 23 | 100.0% |
| ADT402 · August 2024 (Supplementary) | 10 | 9 | 111.1% |
| ADT402 · May 2024 (Regular) | 8 | 8 | 100.0% |
| ADT402 · September 2026 (Supplementary) | 23 | 23 | 100.0% |
| ADT453 · April 2025 (Supplementary) | 23 | 23 | 100.0% |
| ADT453 · December 2023 (Regular) | 22 | 22 | 100.0% |
| ADT453 · November 2024 (Regular) | 15 | 15 | 100.0% |
| AE306 · July 2021 (Regular) | 14 | 14 | 100.0% |
| AET206 · July 2021 (Regular) | 0 | 32 | 0.0% |
| AIT304 · December 2025 (Supplementary) | 27 | 27 | 100.0% |
| AIT304 · January 2024 (Supplementary) | 25 | 25 | 100.0% |
| AIT304 · June 2023 (Regular) | 18 | 18 | 100.0% |
| AIT304 · May 2024 (Regular) | 25 | 25 | 100.0% |
| AIT307 · December 2022 (Regular) | 19 | 19 | 100.0% |
| AIT307 · December 2023 (Regular) | 19 | 17 | 111.8% |
| AIT307 · June 2024 (Supplementary) | 31 | 29 | 106.9% |
| AIT307 · June 2026 (Supplementary) | 17 | 16 | 106.2% |
| AIT307 · May 2025 (Supplementary) | 28 | 28 | 100.0% |
| AIT307 · November 2024 (Regular) | 9 | 9 | 100.0% |
| AIT322 · April 2025 (Regular) | 27 | 27 | 100.0% |
| AIT322 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| AIT322 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| AIT322 · June 2023 (Regular) | 28 | 28 | 100.0% |
| AIT362 · April 2025 (Regular) | 21 | 21 | 100.0% |
| AIT362 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| AIT362 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| AIT362 · June 2023 (Regular) | 16 | 16 | 100.0% |
| AIT401 · April 2025 (Supplementary) | 23 | 23 | 100.0% |
| AIT401 · December 2023 (Regular) | 25 | 25 | 100.0% |
| AIT401 · May 2026 (Supplementary) | 24 | 23 | 104.3% |
| AIT401 · November 2024 (Regular) | 23 | 23 | 100.0% |
| AIT426 · April 2025 (Regular) | 16 | 16 | 100.0% |
| AIT426 · April 2026 (Regular) | 16 | 16 | 100.0% |
| AMT305 · December 2022 (Regular) | 46 | 46 | 100.0% |
| AMT305 · December 2023 (Regular) | 38 | 38 | 100.0% |
| AMT305 · June 2024 (Supplementary) | 56 | 52 | 107.7% |
| AMT305 · June 2026 (Supplementary) | 48 | 46 | 104.3% |
| AMT305 · May 2025 (Regular) | 52 | 52 | 100.0% |
| AMT305 · November 2024 (Regular) | 40 | 40 | 100.0% |
| AMT305 · November 2025 (Regular) | 22 | 22 | 100.0% |
| AMT416 · May 2024 (Regular) | 23 | 23 | 100.0% |
| AMT416 · September 2026 (Supplementary) | 25 | 25 | 100.0% |
| AO401 · December 2021 (Regular) | 8 | 7 | 114.3% |
| AO403 · December 2021 (Regular) | 2 | 2 | 100.0% |
| AO405 · December 2021 (Regular) | 12 | 12 | 100.0% |
| BE100 · April 2018 (Regular) | 66 | 66 | 100.0% |
| BE100 · December 2018 (Regular) | 54 | 54 | 100.0% |
| BE100 · May 2019 (Regular) | 90 | 90 | 100.0% |
| BE101 · December 2017 (Regular) | 108 | 108 | 100.0% |
| BE101 · December 2018 (Regular) | 132 | 126 | 104.8% |
| BE102 · April 2018 (Regular) | 48 | 48 | 100.0% |
| BE102 · May 2019 (Regular) | 84 | 78 | 107.7% |
| BE103 · December 2018 (Regular) | 114 | 114 | 100.0% |
| BE103 · January 2016 (Regular) | 216 | 216 | 100.0% |
| BE110 · April 2018 (Regular) | 36 | 36 | 100.0% |
| BE110 · December 2017 (Regular) | 36 | 36 | 100.0% |
| BE110 · December 2018 (Regular) | 36 | 36 | 100.0% |
| BE110 · May 2019 (Regular) | 30 | 30 | 100.0% |
| BM362 · June 2020 (Regular) | 4 | 4 | 100.0% |
| BT362 · June 2022 (Regular) | 36 | 36 | 100.0% |
| BT362 · June 2023 (Supplementary) | 12 | 12 | 100.0% |
| BT362 · May 2019 (Regular) | 90 | 90 | 100.0% |
| BT362 · May 2023 (Supplementary) | 42 | 42 | 100.0% |
| BT362 · May 2024 (Supplementary) | 60 | 60 | 100.0% |
| BT362 · October 2019 (Supplementary) | 90 | 90 | 100.0% |
| BT362 · October 2022 (Supplementary) | 12 | 12 | 100.0% |
| CCT292 · May 2025 (Regular) | 9 | 9 | 100.0% |
| CCT304 · April 2026 (Regular) | 21 | 21 | 100.0% |
| CCT305 · June 2026 (Supplementary) | 23 | 22 | 104.5% |
| CCT305 · November 2025 (Regular) | 24 | 24 | 100.0% |
| CCT307 · June 2026 (Supplementary) | 16 | 16 | 100.0% |
| CCT352 · April 2026 (Regular) | 0 | 18 | 0.0% |
| CCT394 · April 2026 (Regular) | 0 | 16 | 0.0% |
| CE100 · April 2018 (Regular) | 96 | 96 | 100.0% |
| CE100 · December 2017 (Regular) | 54 | 54 | 100.0% |
| CE100 · December 2018 (Regular) | 72 | 72 | 100.0% |
| CE100 · May 2019 (Regular) | 84 | 84 | 100.0% |
| CE201 · April 2018 (Supplementary) | 14 | 14 | 100.0% |
| CE201 · December 2017 (Regular) | 12 | 12 | 100.0% |
| CE201 · December 2018 (Regular) | 20 | 20 | 100.0% |
| CE201 · December 2019 (Regular) | 18 | 18 | 100.0% |
| CE201 · December 2020 (Supplementary) | 13 | 12 | 108.3% |
| CE201 · December 2022 (Supplementary) | 16 | 16 | 100.0% |
| CE201 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| CE201 · January 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE201 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| CE201 · May 2019 (Supplementary) | 8 | 7 | 114.3% |
| CE201 · September 2020 (Supplementary) | 26 | 24 | 108.3% |
| CE202 · April 2018 (Regular) | 3 | 3 | 100.0% |
| CE202 · August 2021 (Supplementary) | 19 | 19 | 100.0% |
| CE202 · December 2018 (Supplementary) | 17 | 17 | 100.0% |
| CE202 · December 2019 (Supplementary) | 9 | 9 | 100.0% |
| CE202 · June 2022 (Supplementary) | 13 | 13 | 100.0% |
| CE202 · May 2019 (Regular) | 12 | 12 | 100.0% |
| CE202 · May 2023 (Supplementary) | 9 | 8 | 112.5% |
| CE202 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| CE203 · April 2018 (Supplementary) | 13 | 12 | 108.3% |
| CE203 · December 2017 (Regular) | 14 | 14 | 100.0% |
| CE203 · December 2018 (Regular) | 10 | 10 | 100.0% |
| CE203 · December 2019 (Regular) | 19 | 19 | 100.0% |
| CE203 · December 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE203 · December 2022 (Supplementary) | 8 | 8 | 100.0% |
| CE203 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE203 · January 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE203 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| CE203 · May 2019 (Supplementary) | 24 | 23 | 104.3% |
| CE203 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CE204 · April 2018 (Regular) | 20 | 20 | 100.0% |
| CE204 · August 2021 (Supplementary) | 7 | 7 | 100.0% |
| CE204 · December 2018 (Supplementary) | 10 | 10 | 100.0% |
| CE204 · December 2019 (Supplementary) | 11 | 11 | 100.0% |
| CE204 · June 2022 (Supplementary) | 12 | 12 | 100.0% |
| CE204 · September 2020 (Supplementary) | 2 | 2 | 100.0% |
| CE205 · April 2018 (Supplementary) | 1 | 1 | 100.0% |
| CE205 · December 2017 (Regular) | 18 | 18 | 100.0% |
| CE205 · December 2018 (Regular) | 2 | 2 | 100.0% |
| CE205 · December 2019 (Regular) | 9 | 9 | 100.0% |
| CE205 · December 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE205 · December 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE205 · December 2023 (Supplementary) | 12 | 11 | 109.1% |
| CE205 · January 2022 (Supplementary) | 21 | 20 | 105.0% |
| CE205 · June 2024 (Supplementary) | 3 | 3 | 100.0% |
| CE205 · May 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE205 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| CE206 · April 2018 (Regular) | 12 | 12 | 100.0% |
| CE206 · August 2021 (Supplementary) | 32 | 30 | 106.7% |
| CE206 · December 2018 (Supplementary) | 15 | 15 | 100.0% |
| CE206 · December 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE206 · January 2024 (Supplementary) | 25 | 25 | 100.0% |
| CE206 · June 2022 (Supplementary) | 20 | 19 | 105.3% |
| CE206 · May 2019 (Regular) | 7 | 7 | 100.0% |
| CE206 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| CE206 · September 2020 (Supplementary) | 22 | 21 | 104.8% |
| CE207 · April 2018 (Supplementary) | 7 | 6 | 116.7% |
| CE207 · December 2017 (Regular) | 22 | 22 | 100.0% |
| CE207 · December 2018 (Regular) | 4 | 4 | 100.0% |
| CE207 · December 2019 (Regular) | 9 | 9 | 100.0% |
| CE207 · December 2020 (Supplementary) | 20 | 17 | 117.6% |
| CE207 · December 2022 (Supplementary) | 18 | 16 | 112.5% |
| CE207 · December 2023 (Supplementary) | 11 | 9 | 122.2% |
| CE207 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE207 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| CE207 · May 2019 (Supplementary) | 9 | 9 | 100.0% |
| CE207 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| CE208 · April 2018 (Regular) | 18 | 18 | 100.0% |
| CE208 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| CE208 · December 2018 (Supplementary) | 13 | 13 | 100.0% |
| CE208 · December 2019 (Supplementary) | 11 | 8 | 137.5% |
| CE208 · January 2024 (Supplementary) | 9 | 9 | 100.0% |
| CE208 · Lune 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE208 · May 2019 (Regular) | 20 | 20 | 100.0% |
| CE208 · May 2023 (Supplementary) | 26 | 23 | 113.0% |
| CE208 · September 2020 (Supplementary) | 38 | 35 | 108.6% |
| CE301 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| CE301 · December 2017 (Regular) | 13 | 13 | 100.0% |
| CE301 · December 2018 (Regular) | 6 | 6 | 100.0% |
| CE301 · December 2019 (Regular) | 10 | 10 | 100.0% |
| CE301 · December 2023 (Supplementary) | 19 | 19 | 100.0% |
| CE301 · January 2022 (Supplementary) | 17 | 17 | 100.0% |
| CE301 · January 2023 (Supplementary) | 15 | 15 | 100.0% |
| CE301 · June 2024 (Supplementary) | 5 | 5 | 100.0% |
| CE301 · May 2019 (Regular) | 11 | 11 | 100.0% |
| CE301 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| CE302 · April 2018 (Regular) | 2 | 2 | 100.0% |
| CE302 · December 2019 (Supplementary) | 18 | 17 | 105.9% |
| CE302 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| CE302 · July 2021 (Regular) | 11 | 11 | 100.0% |
| CE302 · May 2019 (Regular) | 12 | 12 | 100.0% |
| CE302 · May 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE302 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE302 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| CE302 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| CE303 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| CE303 · December 2017 (Regular) | 7 | 7 | 100.0% |
| CE303 · December 2018 (Regular) | 4 | 4 | 100.0% |
| CE303 · December 2019 (Regular) | 7 | 7 | 100.0% |
| CE303 · December 2020 (Regular) | 4 | 4 | 100.0% |
| CE303 · December 2023 (Supplementary) | 9 | 8 | 112.5% |
| CE303 · January 2023 (Supplementary) | 5 | 5 | 100.0% |
| CE303 · June 2024 (Supplementary) | 6 | 6 | 100.0% |
| CE303 · May 2019 (Supplementary) | 7 | 6 | 116.7% |
| CE303 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| CE304 · April 2018 (Regular) | 13 | 13 | 100.0% |
| CE304 · January 2024 (Supplementary) | 2 | 2 | 100.0% |
| CE304 · July 2021 (Regular) | 9 | 9 | 100.0% |
| CE304 · May 2019 (Regular) | 15 | 15 | 100.0% |
| CE304 · May 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE304 · May 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE304 · May 2024 (Supplementary) | 5 | 5 | 100.0% |
| CE304 · September 2020 (Supplementary) | 6 | 5 | 120.0% |
| CE305 · April 2018 (Supplementary) | 24 | 24 | 100.0% |
| CE305 · December 2017 (Regular) | 18 | 18 | 100.0% |
| CE305 · December 2018 (Regular) | 20 | 20 | 100.0% |
| CE305 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CE305 · December 2020 (Regular) | 23 | 23 | 100.0% |
| CE305 · December 2023 (Supplementary) | 22 | 22 | 100.0% |
| CE305 · January 2022 (Supplementary) | 9 | 9 | 100.0% |
| CE305 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE305 · June 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE305 · May 2019 (Supplementary) | 13 | 13 | 100.0% |
| CE305 · September 2020 (Supplementary) | 22 | 21 | 104.8% |
| CE306 · April 2018 (Regular) | 10 | 10 | 100.0% |
| CE306 · December 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE306 · January 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE306 · July 2021 (Regular) | 18 | 18 | 100.0% |
| CE306 · May 2019 (Regular) | 14 | 14 | 100.0% |
| CE306 · May 2022 (Supplementary) | 12 | 12 | 100.0% |
| CE306 · May 2023 (Supplementary) | 12 | 12 | 100.0% |
| CE306 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| CE306 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| CE307 · April 2018 (Supplementary) | 11 | 11 | 100.0% |
| CE307 · December 2017 (Regular) | 6 | 6 | 100.0% |
| CE307 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CE307 · December 2019 (Regular) | 15 | 15 | 100.0% |
| CE307 · December 2020 (Regular) | 25 | 24 | 104.2% |
| CE307 · December 2023 (Supplementary) | 7 | 6 | 116.7% |
| CE307 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| CE307 · January 2023 (Supplementary) | 14 | 14 | 100.0% |
| CE307 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| CE307 · May 2019 (Supplementary) | 8 | 8 | 100.0% |
| CE307 · September 2020 (Supplementary) | 10 | 9 | 111.1% |
| CE308 · April 2018 (Regular) | 19 | 19 | 100.0% |
| CE308 · December 2019 (Supplementary) | 6 | 6 | 100.0% |
| CE308 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| CE308 · July 2021 (Regular) | 20 | 20 | 100.0% |
| CE308 · May 2019 (Regular) | 14 | 14 | 100.0% |
| CE308 · May 2022 (Supplementary) | 9 | 8 | 112.5% |
| CE308 · May 2023 (Supplementary) | 3 | 3 | 100.0% |
| CE308 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| CE308 · September 2020 (Supplementary) | 18 | 17 | 105.9% |
| CE309 · April 2018 (Supplementary) | 4 | 4 | 100.0% |
| CE309 · December 2017 (Regular) | 11 | 11 | 100.0% |
| CE309 · December 2018 (Regular) | 10 | 10 | 100.0% |
| CE309 · December 2019 (Regular) | 16 | 16 | 100.0% |
| CE309 · December 2023 (Supplementary) | 13 | 12 | 108.3% |
| CE309 · January 2022 (Supplementary) | 11 | 11 | 100.0% |
| CE309 · January 2023 (Supplementary) | 24 | 23 | 104.3% |
| CE309 · May 2019 (Supplementary) | 26 | 24 | 108.3% |
| CE309 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| CE352 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CE352 · July 2021 (Regular) | 46 | 46 | 100.0% |
| CE352 · May 2019 (Regular) | 23 | 23 | 100.0% |
| CE361 · December 2020 (Regular) | 6 | 6 | 100.0% |
| CE361 · January 2022 (Supplementary) | 6 | 5 | 120.0% |
| CE361 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| CE362 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| CE362 · December 2020 (Regular) | 8 | 8 | 100.0% |
| CE362 · January 2024 (Supplementary) | 4 | 4 | 100.0% |
| CE362 · July 2021 (Regular) | 8 | 8 | 100.0% |
| CE362 · May 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE362 · May 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE362 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| CE365 · December 2017 (Regular) | 3 | 3 | 100.0% |
| CE365 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CE365 · December 2019 (Regular) | 6 | 6 | 100.0% |
| CE365 · December 2020 (Regular) | 4 | 4 | 100.0% |
| CE365 · December 2023 (Supplementary) | 6 | 5 | 120.0% |
| CE365 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE365 · January 2023 (Supplementary) | 7 | 5 | 140.0% |
| CE365 · June 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE365 · September 2020 (Supplementary) | 5 | 5 | 100.0% |
| CE366 · January 2024 (Supplementary) | 20 | 18 | 111.1% |
| CE366 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CE366 · May 2022 (Supplementary) | 8 | 8 | 100.0% |
| CE366 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE366 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| CE371 · December 2017 (Regular) | 11 | 11 | 100.0% |
| CE371 · December 2018 (Regular) | 5 | 5 | 100.0% |
| CE371 · December 2019 (Regular) | 14 | 14 | 100.0% |
| CE371 · December 2020 (Regular) | 11 | 11 | 100.0% |
| CE371 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| CE371 · January 2023 (Supplementary) | 10 | 10 | 100.0% |
| CE371 · May 2019 (Supplementary) | 9 | 9 | 100.0% |
| CE371 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CE372 · July 2021 (Regular) | 21 | 21 | 100.0% |
| CE374 · April 2018 (Regular) | 9 | 9 | 100.0% |
| CE374 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CE374 · May 2019 (Regular) | 2 | 2 | 100.0% |
| CE401 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| CE401 · December 2018 (Regular) | 9 | 9 | 100.0% |
| CE401 · December 2019 (Regular) | 8 | 8 | 100.0% |
| CE401 · December 2020 (Regular) | 12 | 12 | 100.0% |
| CE401 · December 2021 (Regular) | 11 | 11 | 100.0% |
| CE401 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| CE401 · January 2023 (Supplementary) | 19 | 19 | 100.0% |
| CE401 · June 2022 (Supplementary) | 18 | 18 | 100.0% |
| CE401 · May 2019 (Supplementary) | 13 | 13 | 100.0% |
| CE401 · May 2024 (Supplementary) | 7 | 7 | 100.0% |
| CE401 · Sept 2020 (Supplementary) | 16 | 15 | 106.7% |
| CE402 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| CE402 · January 2024 (Supplementary) | 13 | 10 | 130.0% |
| CE402 · June 2022 (Regular) | 8 | 8 | 100.0% |
| CE402 · June 2023 (Supplementary) | 14 | 13 | 107.7% |
| CE402 · May 2019 (Regular) | 13 | 13 | 100.0% |
| CE402 · May 2024 (Supplementary) | 10 | 10 | 100.0% |
| CE402 · October 2019 (Supplementary) | 8 | 7 | 114.3% |
| CE402 · October 2022 (Supplementary) | 19 | 19 | 100.0% |
| CE403 · August 2021 (Supplementary) | 10 | 10 | 100.0% |
| CE403 · December 2018 (Regular) | 13 | 13 | 100.0% |
| CE403 · December 2019 (Regular) | 12 | 12 | 100.0% |
| CE403 · December 2020 (Regular) | 12 | 13 | 92.3% |
| CE403 · December 2021 (Regular) | 20 | 20 | 100.0% |
| CE403 · December 2023 (Supplementary) | 10 | 9 | 111.1% |
| CE403 · January 2023 (Supplementary) | 17 | 16 | 106.2% |
| CE403 · June 2022 (Supplementary) | 5 | 4 | 125.0% |
| CE403 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CE403 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| CE403 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| CE404 · August 2021 (Supplementary) | 7 | 6 | 116.7% |
| CE404 · January 2024 (Supplementary) | 11 | 10 | 110.0% |
| CE404 · June 2022 (Regular) | 21 | 22 | 95.5% |
| CE404 · June 2023 (Supplementary) | 12 | 11 | 109.1% |
| CE404 · May 2019 (Regular) | 17 | 17 | 100.0% |
| CE404 · May 2024 (Supplementary) | 21 | 19 | 110.5% |
| CE404 · October 2019 (Supplementary) | 9 | 9 | 100.0% |
| CE404 · October 2022 (Supplementary) | 9 | 9 | 100.0% |
| CE405 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| CE405 · December 2018 (Regular) | 12 | 12 | 100.0% |
| CE405 · December 2019 (Regular) | 17 | 17 | 100.0% |
| CE405 · December 2020 (Regular) | 20 | 20 | 100.0% |
| CE405 · December 2021 (Regular) | 18 | 18 | 100.0% |
| CE405 · December 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE405 · January 2023 (Supplementary) | 3 | 3 | 100.0% |
| CE405 · June 2022 (Supplementary) | 2 | 2 | 100.0% |
| CE405 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CE405 · May 2024 (Supplementary) | 6 | 6 | 100.0% |
| CE405 · September 2020 (Supplementary) | 7 | 7 | 100.0% |
| CE407 · August 2021 (Supplementary) | 25 | 24 | 104.2% |
| CE407 · December 2018 (Regular) | 11 | 11 | 100.0% |
| CE407 · December 2019 (Regular) | 8 | 8 | 100.0% |
| CE407 · December 2020 (Regular) | 15 | 15 | 100.0% |
| CE407 · December 2021 (Regular) | 13 | 13 | 100.0% |
| CE407 · December 2023 (Supplementary) | 10 | 10 | 100.0% |
| CE407 · January 2023 (Supplementary) | 11 | 11 | 100.0% |
| CE407 · June 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE407 · May 2019 (Supplementary) | 17 | 17 | 100.0% |
| CE407 · May 2024 (Supplementary) | 9 | 9 | 100.0% |
| CE407 · September 2020 (Supplementary) | 11 | 11 | 100.0% |
| CE409 · December 2018 (Regular) | 12 | 12 | 100.0% |
| CE409 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CE409 · December 2020 (Regular) | 8 | 8 | 100.0% |
| CE409 · December 2021 (Regular) | 9 | 9 | 100.0% |
| CE409 · December 2023 (Supplementary) | 10 | 10 | 100.0% |
| CE409 · January 2023 (Supplementary) | 8 | 6 | 133.3% |
| CE409 · June 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE409 · May 2019 (Supplementary) | 17 | 14 | 121.4% |
| CE409 · May 2024 (Supplementary) | 12 | 10 | 120.0% |
| CE409 · September 2020 (Supplementary) | 19 | 15 | 126.7% |
| CE462 · May 2019 (Regular) | 6 | 6 | 100.0% |
| CE465 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| CE465 · December 2020 (Regular) | 13 | 13 | 100.0% |
| CE465 · December 2021 (Regular) | 14 | 14 | 100.0% |
| CE465 · December 2023 (Supplementary) | 11 | 11 | 100.0% |
| CE465 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE465 · June 2022 (Supplementary) | 12 | 12 | 100.0% |
| CE467 · December 2020 (Regular) | 17 | 17 | 100.0% |
| CE469 · December 2018 (Regular) | 2 | 2 | 100.0% |
| CE469 · December 2020 (Regular) | 7 | 7 | 100.0% |
| CE469 · December 2021 (Regular) | 8 | 8 | 100.0% |
| CE469 · December 2023 (Supplementary) | 10 | 9 | 111.1% |
| CE469 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| CE469 · June 2022 (Supplementary) | 10 | 10 | 100.0% |
| CE469 · May 2024 (Supplementary) | 7 | 7 | 100.0% |
| CE473 · December 2018 (Regular) | 8 | 8 | 100.0% |
| CE473 · December 2019 (Regular) | 13 | 13 | 100.0% |
| CE473 · December 2020 (Regular) | 13 | 13 | 100.0% |
| CE473 · December 2021 (Regular) | 6 | 6 | 100.0% |
| CE473 · May 2019 (Supplementary) | 5 | 5 | 100.0% |
| CE473 · September 2020 (Supplementary) | 15 | 15 | 100.0% |
| CE474 · August 2021 (Supplementary) | 16 | 12 | 133.3% |
| CE474 · Htne 2022 (Regular) | 13 | 13 | 100.0% |
| CE474 · June 2023 (Supplementary) | 13 | 12 | 108.3% |
| CE474 · May 2019 (Regular) | 10 | 10 | 100.0% |
| CE474 · October 2019 (Supplementary) | 6 | 5 | 120.0% |
| CE474 · October 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE482 · June 2022 (Regular) | 75 | 75 | 100.0% |
| CE482 · June 2023 (Supplementary) | 60 | 60 | 100.0% |
| CE482 · May 2019 (Regular) | 5 | 5 | 100.0% |
| CE482 · May 2024 (Supplementary) | 60 | 60 | 100.0% |
| CE482 · October 2022 (Supplementary) | 45 | 45 | 100.0% |
| CE488 · January 2024 (Supplementary) | 17 | 16 | 106.2% |
| CE488 · June 2022 (Regular) | 11 | 11 | 100.0% |
| CE488 · June 2023 (Supplementary) | 18 | 18 | 100.0% |
| CE488 · May 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE488 · October 2022 (Supplementary) | 15 | 16 | 93.8% |
| CE488 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| CET201 · December 2020 (Regular) | 29 | 30 | 96.7% |
| CET201 · December 2022 (Regular) | 10 | 10 | 100.0% |
| CET201 · December 2023 (Regular) | 15 | 15 | 100.0% |
| CET201 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CET201 · December 2025 (Supplementary) | 24 | 23 | 104.3% |
| CET201 · June 2026 (Supplementary) | 33 | 31 | 106.5% |
| CET201 · May 2025 (Regular) | 20 | 20 | 100.0% |
| CET201 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET202 · April 2025 (Regular) | 23 | 23 | 100.0% |
| CET202 · December 2025 (Supplementary) | 23 | 22 | 104.5% |
| CET202 · January 2024 (Supplementary) | 21 | 20 | 105.0% |
| CET202 · July 2021 (Regular) | 17 | 17 | 100.0% |
| CET202 · June 2022 (Regular) | 14 | 14 | 100.0% |
| CET202 · June 2023 (Regular) | 27 | 26 | 103.8% |
| CET202 · June 2023 (Supplementary) | 23 | 20 | 115.0% |
| CET202 · May 2024 (Regular) | 26 | 26 | 100.0% |
| CET202 · May 2026 (Supplementary) | 28 | 24 | 116.7% |
| CET203 · December 2020 (Regular) | 15 | 15 | 100.0% |
| CET203 · December 2021 (Regular) | 11 | 11 | 100.0% |
| CET203 · December 2022 (Regular) | 21 | 21 | 100.0% |
| CET203 · December 2023 (Regular) | 14 | 14 | 100.0% |
| CET203 · December 2025 (Supplementary) | 14 | 14 | 100.0% |
| CET203 · June 2026 (Supplementary) | 30 | 29 | 103.4% |
| CET203 · May 2025 (Regular) | 30 | 30 | 100.0% |
| CET203 · November 2024 (Regular) | 9 | 9 | 100.0% |
| CET204 · April 2025 (Regular) | 30 | 30 | 100.0% |
| CET204 · December 2025 (Supplementary) | 25 | 25 | 100.0% |
| CET204 · January 2024 (Supplementary) | 15 | 15 | 100.0% |
| CET204 · July 2021 (Regular) | 25 | 25 | 100.0% |
| CET204 · June 2022 (Regular) | 16 | 16 | 100.0% |
| CET204 · June 2023 (Regular) | 16 | 16 | 100.0% |
| CET204 · June 2023 (Supplementary) | 14 | 13 | 107.7% |
| CET204 · May 2024 (Regular) | 17 | 17 | 100.0% |
| CET204 · May 2026 (Supplementary) | 2 | 2 | 100.0% |
| CET205 · December 2020 (Regular) | 5 | 5 | 100.0% |
| CET205 · December 2021 (Regular) | 16 | 16 | 100.0% |
| CET205 · December 2022 (Regular) | 15 | 15 | 100.0% |
| CET205 · December 2023 (Regular) | 8 | 8 | 100.0% |
| CET205 · December 2023 (Supplementary) | 19 | 19 | 100.0% |
| CET205 · December 2025 (Supplementary) | 16 | 16 | 100.0% |
| CET205 · June 2026 (Supplementary) | 16 | 16 | 100.0% |
| CET205 · May 2025 (Regular) | 31 | 31 | 100.0% |
| CET205 · November 2024 (Regular) | 12 | 12 | 100.0% |
| CET206 · April 2025 (Regular) | 31 | 31 | 100.0% |
| CET206 · December 2025 (Supplementary) | 24 | 22 | 109.1% |
| CET206 · January 2024 (Supplementary) | 5 | 5 | 100.0% |
| CET206 · July 2021 (Regular) | 27 | 27 | 100.0% |
| CET206 · June 2022 (Regular) | 19 | 19 | 100.0% |
| CET206 · June 2023 (Regular) | 27 | 27 | 100.0% |
| CET206 · June 2023 (Supplementary) | 28 | 27 | 103.7% |
| CET206 · May 2024 (Regular) | 26 | 26 | 100.0% |
| CET206 · May 2026 (Supplementary) | 16 | 16 | 100.0% |
| CET294 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CET296 · June 2022 (Regular) | 19 | 22 | 86.4% |
| CET296 · June 2023 (Regular) | 21 | 21 | 100.0% |
| CET301 · December 2021 (Regular) | 13 | 13 | 100.0% |
| CET301 · December 2022 (Regular) | 17 | 17 | 100.0% |
| CET301 · December 2023 (Regular) | 11 | 11 | 100.0% |
| CET301 · June 2024 (Supplementary) | 20 | 19 | 105.3% |
| CET301 · June 2026 (Supplementary) | 26 | 24 | 108.3% |
| CET301 · May 2025 (Supplementary) | 10 | 10 | 100.0% |
| CET301 · November 2024 (Regular) | 11 | 10 | 110.0% |
| CET301 · November 2025 (Regular) | 26 | 26 | 100.0% |
| CET302 · December 2025 (Supplementary) | 16 | 16 | 100.0% |
| CET302 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| CET302 · June 2022 (Regular) | 9 | 9 | 100.0% |
| CET302 · June 2023 (Regular) | 13 | 13 | 100.0% |
| CET302 · May 2023 (Supplementary) | 10 | 9 | 111.1% |
| CET302 · May 2024 (Regular) | 10 | 8 | 125.0% |
| CET303 · December 2021 (Regular) | 16 | 16 | 100.0% |
| CET303 · December 2022 (Regular) | 18 | 18 | 100.0% |
| CET303 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CET303 · June 2024 (Supplementary) | 23 | 23 | 100.0% |
| CET303 · June 2026 (Supplementary) | 26 | 26 | 100.0% |
| CET303 · May 2025 (Supplementary) | 29 | 28 | 103.6% |
| CET303 · November 2024 (Regular) | 28 | 28 | 100.0% |
| CET303 · November 2025 (Regular) | 8 | 8 | 100.0% |
| CET304 · December 2025 (Supplementary) | 22 | 22 | 100.0% |
| CET304 · January 2024 (Supplementary) | 16 | 16 | 100.0% |
| CET304 · June 2022 (Regular) | 20 | 20 | 100.0% |
| CET304 · June 2023 (Regular) | 17 | 17 | 100.0% |
| CET304 · May 2023 (Supplementary) | 21 | 21 | 100.0% |
| CET304 · May 2024 (Regular) | 17 | 17 | 100.0% |
| CET305 · December 2021 (Regular) | 24 | 24 | 100.0% |
| CET305 · December 2022 (Regular) | 9 | 9 | 100.0% |
| CET305 · December 2023 (Regular) | 13 | 13 | 100.0% |
| CET305 · June 2024 (Supplementary) | 29 | 29 | 100.0% |
| CET305 · June 2026 (Supplementary) | 31 | 29 | 106.9% |
| CET305 · May 2025 (Regular) | 32 | 32 | 100.0% |
| CET305 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET305 · November 2025 (Regular) | 25 | 25 | 100.0% |
| CET306 · April 2025 (Regular) | 18 | 18 | 100.0% |
| CET306 · December 2025 (Supplementary) | 14 | 14 | 100.0% |
| CET306 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| CET306 · June 2022 (Regular) | 18 | 18 | 100.0% |
| CET306 · June 2023 (Regular) | 15 | 15 | 100.0% |
| CET306 · May 2023 (Supplementary) | 18 | 17 | 105.9% |
| CET306 · May 2024 (Regular) | 8 | 8 | 100.0% |
| CET307 · December 2021 (Regular) | 22 | 22 | 100.0% |
| CET307 · December 2022 (Regular) | 24 | 24 | 100.0% |
| CET307 · December 2023 (Regular) | 19 | 19 | 100.0% |
| CET307 · June 2024 (Supplementary) | 24 | 20 | 120.0% |
| CET307 · June 2026 (Supplementary) | 12 | 10 | 120.0% |
| CET307 · May 2025 (Supplementary) | 26 | 26 | 100.0% |
| CET307 · November 2024 (Regular) | 24 | 24 | 100.0% |
| CET307 · November 2025 (Regular) | 4 | 4 | 100.0% |
| CET309 · December 2021 (Regular) | 19 | 19 | 100.0% |
| CET309 · December 2022 (Regular) | 21 | 21 | 100.0% |
| CET309 · December 2023 (Regular) | 24 | 24 | 100.0% |
| CET309 · June 2024 (Supplementary) | 23 | 23 | 100.0% |
| CET309 · June 2026 (Supplementary) | 2 | 2 | 100.0% |
| CET309 · May 2025 (Regular) | 21 | 21 | 100.0% |
| CET309 · November 2024 (Regular) | 18 | 18 | 100.0% |
| CET309 · November 2025 (Regular) | 21 | 21 | 100.0% |
| CET332 · April 2025 (Regular) | 11 | 29 | 37.9% |
| CET332 · May 2024 (Regular) | 0 | 22 | 0.0% |
| CET352 · April 2025 (Regular) | 23 | 23 | 100.0% |
| CET352 · June 2022 (Regular) | 25 | 25 | 100.0% |
| CET352 · June 2023 (Regular) | 15 | 15 | 100.0% |
| CET352 · May 2023 (Supplementary) | 22 | 22 | 100.0% |
| CET362 · April 2025 (Regular) | 28 | 28 | 100.0% |
| CET362 · June 2022 (Regular) | 20 | 20 | 100.0% |
| CET362 · June 2023 (Regular) | 18 | 18 | 100.0% |
| CET362 · May 2023 (Supplementary) | 17 | 17 | 100.0% |
| CET362 · May 2024 (Regular) | 13 | 13 | 100.0% |
| CET395 · December 2024 (Regular) | 0 | 25 | 0.0% |
| CET396 · June 2022 (Regular) | 0 | 21 | 0.0% |
| CET401 · April 2025 (Supplementary) | 12 | 12 | 100.0% |
| CET401 · December 2022 (Regular) | 12 | 12 | 100.0% |
| CET401 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CET401 · May 2023 (Supplementary) | 12 | 11 | 109.1% |
| CET401 · May 2024 (Supplementary) | 13 | 13 | 100.0% |
| CET401 · May 2026 (Supplementary) | 22 | 22 | 100.0% |
| CET401 · November 2024 (Regular) | 12 | 12 | 100.0% |
| CET402 · August 2024 (Supplementary) | 14 | 14 | 100.0% |
| CET402 · June 2023 (Regular) | 20 | 20 | 100.0% |
| CET402 · May 2024 (Regular) | 10 | 10 | 100.0% |
| CET402 · October 2023 (Supplementary) | 19 | 18 | 105.6% |
| CET402 · September 2025 (Supplementary) | 6 | 6 | 100.0% |
| CET402 · September 2026 (Supplementary) | 21 | 16 | 131.2% |
| CET415 · April 2025 (Supplementary) | 25 | 25 | 100.0% |
| CET415 · December 2022 (Regular) | 16 | 16 | 100.0% |
| CET415 · December 2023 (Regular) | 17 | 17 | 100.0% |
| CET415 · May 2023 (Supplementary) | 15 | 11 | 136.4% |
| CET415 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| CET415 · May 2026 (Supplementary) | 23 | 23 | 100.0% |
| CET415 · November 2025 (Regular) | 27 | 27 | 100.0% |
| CET423 · April 2025 (Supplementary) | 15 | 14 | 107.1% |
| CET423 · December 1000 (Regular) | 22 | 22 | 100.0% |
| CET423 · December 2022 (Regular) | 12 | 12 | 100.0% |
| CET423 · May 2023 (Supplementary) | 19 | 18 | 105.6% |
| CET423 · May 2024 (Supplementary) | 29 | 27 | 107.4% |
| CET423 · May 2026 (Supplementary) | 21 | 21 | 100.0% |
| CET423 · November 2024 (Regular) | 24 | 24 | 100.0% |
| CET423 · November 2025 (Regular) | 24 | 24 | 100.0% |
| CET436 · May 2024 (Regular) | 0 | 19 | 0.0% |
| CET438 · April 2025 (Regular) | 0 | 9 | 0.0% |
| CET438 · April 2026 (Regular) | 0 | 11 | 0.0% |
| CET445 · April 2025 (Supplementary) | 15 | 13 | 115.4% |
| CET445 · December 2022 (Regular) | 9 | 9 | 100.0% |
| CET445 · December 2023 (Regular) | 17 | 17 | 100.0% |
| CET445 · May 2023 (Supplementary) | 11 | 9 | 122.2% |
| CET445 · May 2024 (Supplementary) | 11 | 11 | 100.0% |
| CET445 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET445 · November 2025 (Regular) | 10 | 10 | 100.0% |
| CET453 · December 2023 (Regular) | 12 | 12 | 100.0% |
| CET453 · May 2026 (Supplementary) | 21 | 21 | 100.0% |
| CET453 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET454 · May 2024 (Regular) | 0 | 13 | 0.0% |
| CET456 · June 2023 (Regular) | 19 | 19 | 100.0% |
| CET456 · May 2024 (Regular) | 14 | 14 | 100.0% |
| CET456 · October 2023 (Supplementary) | 24 | 23 | 104.3% |
| CET456 · September 2025 (Supplementary) | 12 | 12 | 100.0% |
| CET456 · September 2026 (Supplementary) | 19 | 16 | 118.8% |
| CET458 · June 2023 (Regular) | 22 | 22 | 100.0% |
| CET458 · May 2024 (Regular) | 9 | 9 | 100.0% |
| CET458 · October 2023 (Supplementary) | 23 | 23 | 100.0% |
| CET458 · September 2025 (Supplementary) | 15 | 15 | 100.0% |
| CET458 · September 2026 (Supplementary) | 17 | 14 | 121.4% |
| CET464 · August 2024 (Supplementary) | 17 | 17 | 100.0% |
| CET464 · June 2023 (Regular) | 23 | 23 | 100.0% |
| CET464 · May 2024 (Regular) | 23 | 23 | 100.0% |
| CET464 · October 2023 (Supplementary) | 10 | 9 | 111.1% |
| CET464 · September 2025 (Supplementary) | 6 | 6 | 100.0% |
| CET464 · September 2026 (Supplementary) | 22 | 20 | 110.0% |
| CET468 · August 2024 (Supplementary) | 18 | 17 | 105.9% |
| CET468 · May 2024 (Regular) | 12 | 12 | 100.0% |
| CET476 · April 2025 (Regular) | 0 | 9 | 0.0% |
| CET476 · April 2026 (Regular) | 0 | 12 | 0.0% |
| CET499 · December 2023 (Regular) | 1 | 19 | 5.3% |
| CH307 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| CH401 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH403 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH407 · December 2021 (Regular) | 9 | 9 | 100.0% |
| CH409 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH467 · December 2021 (Regular) | 8 | 8 | 100.0% |
| CHT204 · July 2021 (Regular) | 0 | 12 | 0.0% |
| CS100 · April 2018 (Regular) | 144 | 144 | 100.0% |
| CS100 · May 2019 (Regular) | 102 | 96 | 106.2% |
| CS201 · April 2018 (Supplementary) | 31 | 31 | 100.0% |
| CS201 · December 2017 (Regular) | 11 | 10 | 110.0% |
| CS201 · December 2018 (Regular) | 26 | 25 | 104.0% |
| CS201 · December 2019 (Regular) | 22 | 22 | 100.0% |
| CS201 · December 2020 (Supplementary) | 26 | 26 | 100.0% |
| CS201 · December 2023 (Supplementary) | 19 | 17 | 111.8% |
| CS201 · Decembet 2022 (Supplementary) | 12 | 10 | 120.0% |
| CS201 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| CS201 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CS201 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS201 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| CS202 · April 2018 (Regular) | 16 | 16 | 100.0% |
| CS202 · August 2021 (Supplementary) | 14 | 12 | 116.7% |
| CS202 · December 2018 (Supplementary) | 4 | 4 | 100.0% |
| CS202 · December 2019 (Supplementary) | 4 | 4 | 100.0% |
| CS202 · January 2024 (Supplementary) | 17 | 15 | 113.3% |
| CS202 · June 2022 (Supplementary) | 18 | 18 | 100.0% |
| CS202 · May 2019 (Regular) | 10 | 10 | 100.0% |
| CS202 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| CS202 · May 2024 (Supplementary) | 22 | 19 | 115.8% |
| CS202 · September 2020 (Supplementary) | 14 | 12 | 116.7% |
| CS203 · April 2018 (Supplementary) | 23 | 23 | 100.0% |
| CS203 · December 2017 (Regular) | 13 | 13 | 100.0% |
| CS203 · December 2018 (Regular) | 14 | 14 | 100.0% |
| CS203 · December 2019 (Regular) | 5 | 5 | 100.0% |
| CS203 · December 2022 (Supplementary) | 9 | 9 | 100.0% |
| CS203 · December 2023 (Supplementary) | 19 | 18 | 105.6% |
| CS203 · Decembet 2020 (Supplementary) | 20 | 19 | 105.3% |
| CS203 · January 2022 (Supplementary) | 4 | 4 | 100.0% |
| CS203 · June 2024 (Supplementary) | 14 | 11 | 127.3% |
| CS203 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| CS203 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CS204 · April 2018 (Regular) | 22 | 22 | 100.0% |
| CS204 · August 2021 (Supplementary) | 16 | 15 | 106.7% |
| CS204 · December 2018 (Supplementary) | 23 | 23 | 100.0% |
| CS204 · December 2019 (Supplementary) | 21 | 21 | 100.0% |
| CS204 · January 2024 (Supplementary) | 21 | 17 | 123.5% |
| CS204 · June 2022 (Supplementary) | 11 | 11 | 100.0% |
| CS204 · May 2023 (Supplementary) | 20 | 20 | 100.0% |
| CS204 · May 2024 (Supplementary) | 10 | 9 | 111.1% |
| CS204 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| CS205 · April 2018 (Supplementary) | 18 | 18 | 100.0% |
| CS205 · December 2017 (Regular) | 19 | 19 | 100.0% |
| CS205 · December 2018 (Regular) | 7 | 7 | 100.0% |
| CS205 · December 2019 (Regular) | 14 | 14 | 100.0% |
| CS205 · December 2020 (Supplementary) | 17 | 17 | 100.0% |
| CS205 · December 2022 (Supplementary) | 13 | 13 | 100.0% |
| CS205 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CS205 · January 2022 (Supplementary) | 18 | 16 | 112.5% |
| CS205 · June 2024 (Supplementary) | 21 | 20 | 105.0% |
| CS205 · May 2019 (Supplementary) | 16 | 17 | 94.1% |
| CS205 · September 2020 (Supplementary) | 26 | 25 | 104.0% |
| CS206 · April 2018 (Regular) | 18 | 18 | 100.0% |
| CS206 · August 2021 (Supplementary) | 20 | 19 | 105.3% |
| CS206 · December 2018 (Supplementary) | 8 | 7 | 114.3% |
| CS206 · December 2019 (Supplementary) | 34 | 30 | 113.3% |
| CS206 · January 2024 (Supplementary) | 4 | 4 | 100.0% |
| CS206 · June 2022 (Supplementary) | 4 | 4 | 100.0% |
| CS206 · May 2019 (Regular) | 14 | 14 | 100.0% |
| CS206 · May 2023 (Supplementary) | 23 | 21 | 109.5% |
| CS206 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS206 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS207 · April 2018 (Supplementary) | 4 | 3 | 133.3% |
| CS207 · December 2017 (Regular) | 3 | 3 | 100.0% |
| CS207 · December 2018 (Regular) | 19 | 20 | 95.0% |
| CS207 · December 2019 (Regular) | 6 | 6 | 100.0% |
| CS207 · December 2020 (Supplementary) | 25 | 25 | 100.0% |
| CS207 · December 2022 (Supplementary) | 13 | 13 | 100.0% |
| CS207 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| CS207 · January 2022 (Regular) | 14 | 14 | 100.0% |
| CS207 · June 2024 (Supplementary) | 17 | 17 | 100.0% |
| CS207 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CS207 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS208 · April 2018 (Regular) | 27 | 27 | 100.0% |
| CS208 · August 2021 (Supplementary) | 32 | 32 | 100.0% |
| CS208 · December 2018 (Supplementary) | 26 | 26 | 100.0% |
| CS208 · December 2019 (Supplementary) | 14 | 12 | 116.7% |
| CS208 · January 2024 (Supplementary) | 20 | 21 | 95.2% |
| CS208 · June 2022 (Supplementary) | 19 | 18 | 105.6% |
| CS208 · May 2019 (Regular) | 10 | 10 | 100.0% |
| CS208 · May 2023 (Supplementary) | 32 | 26 | 123.1% |
| CS208 · May 2024 (Supplementary) | 9 | 7 | 128.6% |
| CS208 · September 2020 (Supplementary) | 17 | 15 | 113.3% |
| CS301 · April 2018 (Supplementary) | 14 | 14 | 100.0% |
| CS301 · December 2017 (Regular) | 14 | 14 | 100.0% |
| CS301 · December 2018 (Regular) | 24 | 24 | 100.0% |
| CS301 · December 2019 (Regular) | 16 | 16 | 100.0% |
| CS301 · December 2020 (Regular) | 15 | 15 | 100.0% |
| CS301 · December 2023 (Supplementary) | 4 | 4 | 100.0% |
| CS301 · January 2022 (Supplementary) | 4 | 3 | 133.3% |
| CS301 · January 2023 (Supplementary) | 17 | 17 | 100.0% |
| CS301 · June 2024 (Supplementary) | 3 | 2 | 150.0% |
| CS301 · May 2019 (Regular) | 16 | 17 | 94.1% |
| CS301 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| CS302 · April 2018 (Regular) | 10 | 10 | 100.0% |
| CS302 · December 2019 (Supplementary) | 15 | 13 | 115.4% |
| CS302 · January 2024 (Supplementary) | 25 | 24 | 104.2% |
| CS302 · July 2021 (Regular) | 13 | 12 | 108.3% |
| CS302 · May 2019 (Regular) | 20 | 20 | 100.0% |
| CS302 · May 2022 (Supplementary) | 17 | 17 | 100.0% |
| CS302 · May 2023 (Supplementary) | 15 | 14 | 107.1% |
| CS302 · May 2024 (Supplementary) | 5 | 5 | 100.0% |
| CS302 · September 2020 (Supplementary) | 4 | 2 | 200.0% |
| CS303 · April 2018 (Supplementary) | 18 | 17 | 105.9% |
| CS303 · December 2017 (Regular) | 4 | 4 | 100.0% |
| CS303 · December 2018 (Regular) | 11 | 11 | 100.0% |
| CS303 · December 2019 (Regular) | 19 | 19 | 100.0% |
| CS303 · December 2020 (Regular) | 17 | 17 | 100.0% |
| CS303 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CS303 · January 2023 (Supplementary) | 19 | 19 | 100.0% |
| CS303 · June 2024 (Supplementary) | 15 | 15 | 100.0% |
| CS303 · May 2019 (Supplementary) | 6 | 6 | 100.0% |
| CS303 · September 2020 (Supplementary) | 24 | 22 | 109.1% |
| CS304 · April 2018 (Regular) | 11 | 11 | 100.0% |
| CS304 · December 2019 (Supplementary) | 4 | 3 | 133.3% |
| CS304 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| CS304 · July 2021 (Regular) | 13 | 13 | 100.0% |
| CS304 · May 2019 (Regular) | 15 | 15 | 100.0% |
| CS304 · May 2022 (Supplementary) | 17 | 17 | 100.0% |
| CS304 · May 2023 (Supplementary) | 23 | 22 | 104.5% |
| CS304 · May 2024 (Supplementary) | 17 | 18 | 94.4% |
| CS304 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| CS305 · April 2018 (Supplementary) | 10 | 10 | 100.0% |
| CS305 · December 2017 (Regular) | 9 | 9 | 100.0% |
| CS305 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CS305 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CS305 · December 2020 (Regular) | 17 | 17 | 100.0% |
| CS305 · December 2023 (Supplementary) | 6 | 6 | 100.0% |
| CS305 · January 2022 (Supplementary) | 12 | 12 | 100.0% |
| CS305 · January 2023 (Supplementary) | 15 | 14 | 107.1% |
| CS305 · June 2024 (Supplementary) | 5 | 4 | 125.0% |
| CS305 · May 2019 (Supplementary) | 18 | 18 | 100.0% |
| CS305 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| CS306 · April 2018 (Regular) | 21 | 21 | 100.0% |
| CS306 · December 2019 (Supplementary) | 16 | 15 | 106.7% |
| CS306 · January 2024 (Supplementary) | 28 | 25 | 112.0% |
| CS306 · July 2021 (Regular) | 11 | 11 | 100.0% |
| CS306 · May 2019 (Regular) | 17 | 17 | 100.0% |
| CS306 · May 2022 (Supplementary) | 16 | 13 | 123.1% |
| CS306 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| CS306 · May 2024 (Supplementary) | 25 | 23 | 108.7% |
| CS306 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| CS307 · April 2018 (Supplementary) | 27 | 26 | 103.8% |
| CS307 · December 2017 (Regular) | 22 | 22 | 100.0% |
| CS307 · December 2018 (Regular) | 20 | 20 | 100.0% |
| CS307 · December 2019 (Regular) | 15 | 15 | 100.0% |
| CS307 · December 2020 (Regular) | 24 | 24 | 100.0% |
| CS307 · December 2023 (Supplementary) | 22 | 21 | 104.8% |
| CS307 · January 2022 (Supplementary) | 17 | 16 | 106.2% |
| CS307 · January 2023 (Supplementary) | 11 | 11 | 100.0% |
| CS307 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| CS307 · May 2019 (Supplementary) | 17 | 16 | 106.2% |
| CS307 · September 2020 (Supplementary) | 17 | 17 | 100.0% |
| CS308 · April 2018 (Regular) | 20 | 20 | 100.0% |
| CS308 · December 2019 (Supplementary) | 16 | 16 | 100.0% |
| CS308 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| CS308 · July 2021 (Regular) | 6 | 6 | 100.0% |
| CS308 · May 2019 (Regular) | 23 | 23 | 100.0% |
| CS308 · May 2022 (Supplementary) | 6 | 5 | 120.0% |
| CS308 · May 2023 (Supplementary) | 18 | 15 | 120.0% |
| CS308 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| CS308 · September 2020 (Supplementary) | 29 | 29 | 100.0% |
| CS309 · April 2018 (Supplementary) | 2 | 2 | 100.0% |
| CS309 · December 2017 (Regular) | 13 | 13 | 100.0% |
| CS309 · December 2019 (Regular) | 10 | 10 | 100.0% |
| CS309 · December 2020 (Regular) | 8 | 8 | 100.0% |
| CS309 · December 2023 (Supplementary) | 14 | 12 | 116.7% |
| CS309 · January 2022 (Supplementary) | 10 | 11 | 90.9% |
| CS309 · January 2023 (Supplementary) | 10 | 9 | 111.1% |
| CS309 · May 2019 (Supplementary) | 14 | 14 | 100.0% |
| CS309 · September 2020 (Supplementary) | 7 | 7 | 100.0% |
| CS352 · December 2019 (Regular) | 9 | 9 | 100.0% |
| CS352 · July 2021 (Regular) | 59 | 59 | 100.0% |
| CS352 · May 2019 (Regular) | 45 | 45 | 100.0% |
| CS352 · May 2022 (Supplementary) | 36 | 28 | 128.6% |
| CS361 · April 2018 (Supplementary) | 16 | 15 | 106.7% |
| CS361 · December 2017 (Regular) | 17 | 17 | 100.0% |
| CS361 · December 2018 (Regular) | 7 | 7 | 100.0% |
| CS361 · December 2019 (Regular) | 15 | 15 | 100.0% |
| CS361 · December 2020 (Regular) | 21 | 21 | 100.0% |
| CS361 · December 2023 (Supplementary) | 24 | 21 | 114.3% |
| CS361 · January 2022 (Supplementary) | 11 | 11 | 100.0% |
| CS361 · January 2023 (Supplementary) | 17 | 17 | 100.0% |
| CS361 · June 2024 (Supplementary) | 15 | 15 | 100.0% |
| CS361 · May 2019 (Supplementary) | 21 | 20 | 105.0% |
| CS361 · September 2020 (Supplementary) | 14 | 13 | 107.7% |
| CS364 · April 2018 (Regular) | 4 | 4 | 100.0% |
| CS364 · December 2019 (Supplementary) | 9 | 9 | 100.0% |
| CS364 · January 2024 (Supplementary) | 14 | 14 | 100.0% |
| CS364 · July 2021 (Regular) | 14 | 14 | 100.0% |
| CS364 · June 2020 (Regular) | 9 | 9 | 100.0% |
| CS364 · May 2019 (Regular) | 11 | 11 | 100.0% |
| CS364 · May 2022 (Supplementary) | 6 | 6 | 100.0% |
| CS364 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| CS364 · September 2020 (Supplementary) | 18 | 14 | 128.6% |
| CS365 · December 2018 (Regular) | 23 | 23 | 100.0% |
| CS365 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CS365 · December 2020 (Regular) | 13 | 12 | 108.3% |
| CS365 · January 2022 (Supplementary) | 13 | 13 | 100.0% |
| CS365 · May 2019 (Supplementary) | 17 | 16 | 106.2% |
| CS366 · January 2024 (Supplementary) | 17 | 16 | 106.2% |
| CS366 · July 2021 (Regular) | 12 | 12 | 100.0% |
| CS366 · May 2022 (Supplementary) | 26 | 23 | 113.0% |
| CS367 · April 2018 (Supplementary) | 23 | 22 | 104.5% |
| CS367 · December 2017 (Regular) | 19 | 19 | 100.0% |
| CS367 · December 2018 (Regular) | 24 | 24 | 100.0% |
| CS367 · December 2019 (Regular) | 6 | 6 | 100.0% |
| CS367 · January 2022 (Supplementary) | 1 | 1 | 100.0% |
| CS367 · January 2023 (Supplementary) | 18 | 17 | 105.9% |
| CS367 · May 2019 (Supplementary) | 15 | 15 | 100.0% |
| CS367 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS368 · April 2018 (Regular) | 9 | 9 | 100.0% |
| CS368 · December 2019 (Supplementary) | 21 | 20 | 105.0% |
| CS368 · January 2024 (Supplementary) | 12 | 11 | 109.1% |
| CS368 · July 2021 (Regular) | 29 | 29 | 100.0% |
| CS368 · May 2019 (Regular) | 22 | 22 | 100.0% |
| CS368 · May 2022 (Supplementary) | 21 | 20 | 105.0% |
| CS368 · May 2023 (Supplementary) | 23 | 22 | 104.5% |
| CS368 · May 2024 (Supplementary) | 4 | 3 | 133.3% |
| CS368 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| CS372 · April 2018 (Regular) | 13 | 13 | 100.0% |
| CS372 · May 2019 (Regular) | 4 | 4 | 100.0% |
| CS401 · December 2018 (Regular) | 23 | 23 | 100.0% |
| CS401 · December 2019 (Regular) | 30 | 30 | 100.0% |
| CS401 · December 2020 (Regular) | 21 | 21 | 100.0% |
| CS401 · December 2021 (Regular) | 18 | 18 | 100.0% |
| CS401 · December 2023 (Supplementary) | 19 | 16 | 118.8% |
| CS401 · January 2023 (Supplementary) | 22 | 21 | 104.8% |
| CS401 · June 2022 (Supplementary) | 21 | 18 | 116.7% |
| CS401 · May 2019 (Supplementary) | 28 | 27 | 103.7% |
| CS401 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| CS401 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS402 · August 2021 (Supplementary) | 17 | 15 | 113.3% |
| CS402 · January 2024 (Supplementary) | 24 | 23 | 104.3% |
| CS402 · June 2022 (Regular) | 26 | 26 | 100.0% |
| CS402 · June 2023 (Supplementary) | 23 | 24 | 95.8% |
| CS402 · May 2024 (Supplementary) | 24 | 23 | 104.3% |
| CS402 · October 2019 (Supplementary) | 11 | 9 | 122.2% |
| CS402 · October 2022 (Supplementary) | 12 | 11 | 109.1% |
| CS402 · September 2020 (Supplementary) | 28 | 25 | 112.0% |
| CS403 · August 2021 (Supplementary) | 10 | 10 | 100.0% |
| CS403 · December 2018 (Regular) | 9 | 9 | 100.0% |
| CS403 · December 2019 (Regular) | 13 | 13 | 100.0% |
| CS403 · December 2020 (Regular) | 26 | 25 | 104.0% |
| CS403 · December 2021 (Regular) | 21 | 21 | 100.0% |
| CS403 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| CS403 · January 2023 (Supplementary) | 27 | 26 | 103.8% |
| CS403 · June 2022 (Supplementary) | 17 | 16 | 106.2% |
| CS403 · June 2024 (Supplementary) | 26 | 24 | 108.3% |
| CS403 · May 2019 (Supplementary) | 22 | 17 | 129.4% |
| CS403 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
| CS404 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| CS404 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| CS404 · June 2022 (Regular) | 16 | 16 | 100.0% |
| CS404 · June 2023 (Supplementary) | 19 | 16 | 118.8% |
| CS404 · May 2019 (Regular) | 24 | 24 | 100.0% |
| CS404 · May 2024 (Supplementary) | 24 | 24 | 100.0% |
| CS404 · October 2019 (Supplementary) | 20 | 20 | 100.0% |
| CS404 · October 2022 (Supplementary) | 25 | 24 | 104.2% |
| CS404 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| CS405 · August 2021 (Supplementary) | 28 | 27 | 103.7% |
| CS405 · December 2018 (Regular) | 12 | 12 | 100.0% |
| CS405 · December 2019 (Regular) | 24 | 24 | 100.0% |
| CS405 · December 2020 (Regular) | 20 | 20 | 100.0% |
| CS405 · December 2021 (Regular) | 14 | 14 | 100.0% |
| CS405 · December 2023 (Supplementary) | 11 | 11 | 100.0% |
| CS405 · January 2023 (Supplementary) | 15 | 14 | 107.1% |
| CS405 · June 2024 (Supplementary) | 26 | 26 | 100.0% |
| CS405 · Lune 2022 (Supplementary) | 22 | 21 | 104.8% |
| CS405 · May 2019 (Supplementary) | 22 | 21 | 104.8% |
| CS405 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| CS407 · August 2021 (Supplementary) | 22 | 20 | 110.0% |
| CS407 · December 2018 (Regular) | 11 | 11 | 100.0% |
| CS407 · December 2019 (Regular) | 15 | 15 | 100.0% |
| CS407 · December 2020 (Regular) | 28 | 28 | 100.0% |
| CS407 · December 2021 (Regular) | 19 | 19 | 100.0% |
| CS407 · December 2023 (Supplementary) | 14 | 13 | 107.7% |
| CS407 · January 2023 (Supplementary) | 27 | 25 | 108.0% |
| CS407 · June 2022 (Supplementary) | 11 | 10 | 110.0% |
| CS407 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| CS407 · May 2024 (Supplementary) | 25 | 23 | 108.7% |
| CS407 · September 2020 (Supplementary) | 27 | 25 | 108.0% |
| CS409 · December 2018 (Regular) | 23 | 23 | 100.0% |
| CS409 · December 2019 (Regular) | 22 | 22 | 100.0% |
| CS409 · December 2020 (Regular) | 16 | 16 | 100.0% |
| CS409 · December 2021 (Regular) | 24 | 24 | 100.0% |
| CS409 · December 2023 (Supplementary) | 17 | 16 | 106.2% |
| CS409 · January 2023 (Supplementary) | 20 | 19 | 105.3% |
| CS409 · June 2022 (Supplementary) | 21 | 21 | 100.0% |
| CS409 · May 2019 (Supplementary) | 27 | 25 | 108.0% |
| CS409 · May 2024 (Supplementary) | 21 | 20 | 105.0% |
| CS409 · September 2020 (Supplementary) | 21 | 18 | 116.7% |
| CS463 · August 2021 (Supplementary) | 23 | 19 | 121.1% |
| CS463 · September 2020 (Supplementary) | 21 | 20 | 105.0% |
| CS465 · August 2021 (Supplementary) | 10 | 9 | 111.1% |
| CS465 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CS465 · December 2019 (Regular) | 14 | 14 | 100.0% |
| CS465 · December 2020 (Regular) | 14 | 14 | 100.0% |
| CS465 · December 2021 (Regular) | 12 | 11 | 109.1% |
| CS465 · December 2023 (Supplementary) | 27 | 27 | 100.0% |
| CS465 · January 2023 (Supplementary) | 11 | 10 | 110.0% |
| CS465 · June 2022 (Supplementary) | 14 | 14 | 100.0% |
| CS465 · May 2019 (Supplementary) | 20 | 19 | 105.3% |
| CS465 · May 2024 (Supplementary) | 20 | 19 | 105.3% |
| CS465 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CS467 · December 2018 (Regular) | 25 | 25 | 100.0% |
| CS467 · December 2019 (Regular) | 19 | 19 | 100.0% |
| CS467 · December 2020 (Regular) | 11 | 11 | 100.0% |
| CS467 · December 2021 (Regular) | 16 | 16 | 100.0% |
| CS467 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CS467 · January 2023 (Supplementary) | 14 | 12 | 116.7% |
| CS467 · June 2022 (Supplementary) | 11 | 9 | 122.2% |
| CS467 · May 2019 (Supplementary) | 29 | 28 | 103.6% |
| CS467 · May 2024 (Supplementary) | 19 | 18 | 105.6% |
| CS467 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| CS468 · August 2021 (Supplementary) | 21 | 19 | 110.5% |
| CS468 · May 2019 (Regular) | 19 | 19 | 100.0% |
| CS468 · October 2019 (Supplementary) | 21 | 20 | 105.0% |
| CS468 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| CS472 · January 2024 (Supplementary) | 19 | 17 | 111.8% |
| CS472 · June 2022 (Regular) | 23 | 23 | 100.0% |
| CS472 · June 2023 (Supplementary) | 23 | 21 | 109.5% |
| CS472 · May 2019 (Regular) | 25 | 24 | 104.2% |
| CS472 · May 2024 (Supplementary) | 18 | 13 | 138.5% |
| CS472 · October 2019 (Supplementary) | 25 | 21 | 119.0% |
| CS472 · October 2022 (Supplementary) | 29 | 26 | 111.5% |
| CS472 · September 2020 (Supplementary) | 28 | 23 | 121.7% |
| CST201 · December 2020 (Regular) | 40 | 40 | 100.0% |
| CST201 · December 2021 (Regular) | 40 | 40 | 100.0% |
| CST201 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST201 · December 2023 (Regular) | 32 | 32 | 100.0% |
| CST201 · December 2023 (Supplementary) | 4 | 4 | 100.0% |
| CST201 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| CST201 · June 2026 (Supplementary) | 26 | 26 | 100.0% |
| CST201 · May 2025 (Supplementary) | 36 | 36 | 100.0% |
| CST201 · November 2024 (Regular) | 40 | 40 | 100.0% |
| CST202 · April 2025 (Regular) | 24 | 24 | 100.0% |
| CST202 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST202 · January 2026 (Supplementary) | 20 | 20 | 100.0% |
| CST202 · July 2021 (Regular) | 19 | 19 | 100.0% |
| CST202 · June 2022 (Regular) | 21 | 21 | 100.0% |
| CST202 · June 2023 (Regular) | 25 | 25 | 100.0% |
| CST202 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| CST202 · May 2024 (Regular) | 20 | 20 | 100.0% |
| CST202 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| CST203 · December 2020 (Regular) | 25 | 25 | 100.0% |
| CST203 · December 2021 (Regular) | 29 | 29 | 100.0% |
| CST203 · December 2022 (Regular) | 26 | 25 | 104.0% |
| CST203 · December 2023 (Regular) | 23 | 23 | 100.0% |
| CST203 · December 2025 (Supplementary) | 24 | 23 | 104.3% |
| CST203 · June 2026 (Supplementary) | 4 | 3 | 133.3% |
| CST203 · May 2025 (Regular) | 30 | 30 | 100.0% |
| CST203 · November 2024 (Regular) | 23 | 19 | 121.1% |
| CST204 · April 2025 (Regular) | 25 | 25 | 100.0% |
| CST204 · December 2025 (Supplementary) | 9 | 9 | 100.0% |
| CST204 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| CST204 · July 2021 (Regular) | 22 | 22 | 100.0% |
| CST204 · June 2022 (Regular) | 36 | 36 | 100.0% |
| CST204 · June 2023 (Regular) | 9 | 9 | 100.0% |
| CST204 · June 2023 (Supplementary) | 26 | 26 | 100.0% |
| CST204 · June 2024 (Regular) | 25 | 25 | 100.0% |
| CST204 · May 2026 (Supplementary) | 2 | 2 | 100.0% |
| CST205 · December 2020 (Regular) | 25 | 25 | 100.0% |
| CST205 · December 2021 (Regular) | 25 | 25 | 100.0% |
| CST205 · December 2022 (Regular) | 9 | 9 | 100.0% |
| CST205 · December 2023 (Regular) | 11 | 11 | 100.0% |
| CST205 · December 2023 (Supplementary) | 5 | 5 | 100.0% |
| CST205 · December 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST205 · June 2026 (Supplementary) | 4 | 4 | 100.0% |
| CST205 · May 2025 (Regular) | 39 | 39 | 100.0% |
| CST205 · November 2024 (Regular) | 19 | 19 | 100.0% |
| CST206 · April 2025 (Regular) | 19 | 19 | 100.0% |
| CST206 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST206 · January 2026 (Supplementary) | 22 | 22 | 100.0% |
| CST206 · July 2021 (Regular) | 13 | 13 | 100.0% |
| CST206 · June 2022 (Regular) | 27 | 27 | 100.0% |
| CST206 · June 2023 (Regular) | 33 | 33 | 100.0% |
| CST206 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| CST281 · December 2020 (Regular) | 16 | 18 | 88.9% |
| CST281 · December 2021 (Regular) | 19 | 34 | 55.9% |
| CST281 · December 2022 (Regular) | 0 | 25 | 0.0% |
| CST281 · December 2023 (Regular) | 25 | 27 | 92.6% |
| CST281 · December 2024 (Regular) | 24 | 24 | 100.0% |
| CST282 · July 2021 (Regular) | 0 | 16 | 0.0% |
| CST282 · June 2023 (Regular) | 0 | 19 | 0.0% |
| CST283 · December 2020 (Regular) | 10 | 10 | 100.0% |
| CST283 · December 2021 (Regular) | 21 | 34 | 61.8% |
| CST283 · December 2022 (Regular) | 9 | 21 | 42.9% |
| CST283 · December 2023 (Regular) | 1 | 8 | 12.5% |
| CST283 · December 2024 (Regular) | 21 | 22 | 95.5% |
| CST284 · June 2022 (Regular) | 38 | 58 | 65.5% |
| CST284 · June 2023 (Regular) | 0 | 62 | 0.0% |
| CST284 · May 2025 (Regular) | 32 | 48 | 66.7% |
| CST285 · December 2020 (Regular) | 4 | 23 | 17.4% |
| CST292 · July 2021 (Regular) | 22 | 23 | 95.7% |
| CST292 · June 2022 (Regular) | 5 | 8 | 62.5% |
| CST292 · June 2023 (Regular) | 9 | 9 | 100.0% |
| CST292 · May 2025 (Regular) | 22 | 27 | 81.5% |
| CST294 · July 2021 (Regular) | 11 | 23 | 47.8% |
| CST294 · May 2025 (Regular) | 25 | 28 | 89.3% |
| CST301 · December 2021 (Regular) | 21 | 21 | 100.0% |
| CST301 · December 2022 (Regular) | 15 | 15 | 100.0% |
| CST301 · December 2023 (Regular) | 19 | 19 | 100.0% |
| CST301 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST301 · June 2026 (Supplementary) | 12 | 10 | 120.0% |
| CST301 · May 2025 (Supplementary) | 22 | 22 | 100.0% |
| CST301 · November 2024 (Regular) | 25 | 25 | 100.0% |
| CST301 · November 2025 (Regular) | 6 | 6 | 100.0% |
| CST302 · December 2025 (Supplementary) | 25 | 22 | 113.6% |
| CST302 · January 2024 (Supplementary) | 9 | 9 | 100.0% |
| CST302 · June 2022 (Regular) | 20 | 20 | 100.0% |
| CST302 · June 2023 (Regular) | 24 | 24 | 100.0% |
| CST302 · May 2023 (Supplementary) | 24 | 24 | 100.0% |
| CST302 · May 2024 (Regular) | 22 | 22 | 100.0% |
| CST303 · Decdmber 2023 (Regular) | 26 | 26 | 100.0% |
| CST303 · December 2021 (Regular) | 21 | 21 | 100.0% |
| CST303 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST303 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| CST303 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| CST303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST303 · November 2024 (Regular) | 18 | 18 | 100.0% |
| CST303 · November 2025 (Regular) | 16 | 15 | 106.7% |
| CST304 · December 2025 (Supplementary) | 22 | 21 | 104.8% |
| CST304 · January 2024 (Supplementary) | 8 | 9 | 88.9% |
| CST304 · June 2022 (Regular) | 26 | 26 | 100.0% |
| CST304 · June 2023 (Regular) | 23 | 23 | 100.0% |
| CST304 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| CST304 · May 2024 (Regular) | 26 | 26 | 100.0% |
| CST305 · December 2021 (Regular) | 17 | 17 | 100.0% |
| CST305 · December 2022 (Regular) | 24 | 24 | 100.0% |
| CST305 · December 2023 (Regular) | 27 | 27 | 100.0% |
| CST305 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CST305 · June 2026 (Supplementary) | 9 | 9 | 100.0% |
| CST305 · May 2025 (Regular) | 29 | 29 | 100.0% |
| CST305 · November 2024 (Regular) | 20 | 20 | 100.0% |
| CST305 · November 2025 (Regular) | 5 | 5 | 100.0% |
| CST306 · April 2025 (Regular) | 28 | 28 | 100.0% |
| CST306 · December 2025 (Supplementary) | 2 | 2 | 100.0% |
| CST306 · January 2024 (Supplementary) | 9 | 10 | 90.0% |
| CST306 · June 2022 (Regular) | 24 | 24 | 100.0% |
| CST306 · June 2023 (Regular) | 14 | 13 | 107.7% |
| CST306 · May 2023 (Supplementary) | 19 | 18 | 105.6% |
| CST306 · May 2024 (Regular) | 12 | 12 | 100.0% |
| CST307 · December 2021 (Regular) | 20 | 20 | 100.0% |
| CST307 · December 2022 (Regular) | 11 | 11 | 100.0% |
| CST307 · December 2023 (Regular) | 21 | 21 | 100.0% |
| CST307 · June 2024 (Supplementary) | 11 | 11 | 100.0% |
| CST307 · June 2026 (Supplementary) | 10 | 10 | 100.0% |
| CST307 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST307 · November 2024 (Regular) | 26 | 26 | 100.0% |
| CST307 · November 2025 (Regular) | 30 | 29 | 103.4% |
| CST309 · December 2021 (Regular) | 16 | 16 | 100.0% |
| CST309 · December 2022 (Regular) | 24 | 24 | 100.0% |
| CST309 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CST309 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST309 · June 2026 (Supplementary) | 23 | 22 | 104.5% |
| CST309 · May 2025 (Regular) | 30 | 30 | 100.0% |
| CST309 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CST309 · November 2025 (Regular) | 7 | 7 | 100.0% |
| CST362 · April 2025 (Regular) | 32 | 32 | 100.0% |
| CST362 · December 2025 (Supplementary) | 33 | 33 | 100.0% |
| CST362 · January 2024 (Supplementary) | 34 | 31 | 109.7% |
| CST362 · June 2022 (Regular) | 24 | 23 | 104.3% |
| CST362 · June 2023 (Regular) | 29 | 29 | 100.0% |
| CST362 · May 2023 (Supplementary) | 32 | 28 | 114.3% |
| CST372 · April 2026 (Regular) | 19 | 19 | 100.0% |
| CST381 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CST381 · December 2023 (Regular) | 23 | 23 | 100.0% |
| CST382 · June 2022 (Regular) | 18 | 17 | 105.9% |
| CST382 · May 2025 (Regular) | 29 | 29 | 100.0% |
| CST393 · December 2021 (Regular) | 15 | 15 | 100.0% |
| CST393 · December 2022 (Regular) | 15 | 15 | 100.0% |
| CST393 · December 2023 (Regular) | 23 | 23 | 100.0% |
| CST393 · December 2024 (Regular) | 22 | 22 | 100.0% |
| CST394 · June 2023 (Regular) | 18 | 18 | 100.0% |
| CST394 · May 2025 (Regular) | 29 | 28 | 103.6% |
| CST395 · December 2021 (Regular) | 12 | 12 | 100.0% |
| CST395 · December 2024 (Regular) | 15 | 16 | 93.8% |
| CST396 · April 2026 (Regular) | 32 | 32 | 100.0% |
| CST401 · April 2025 (Regular) | 26 | 25 | 104.0% |
| CST401 · December 2022 (Regular) | 30 | 30 | 100.0% |
| CST401 · December 2023 (Regular) | 14 | 14 | 100.0% |
| CST401 · May 2023 (Supplementary) | 32 | 30 | 106.7% |
| CST401 · May 2024 (Regular) | 9 | 9 | 100.0% |
| CST401 · May 2024 (Supplementary) | 18 | 17 | 105.9% |
| CST401 · May 2026 (Supplementary) | 14 | 13 | 107.7% |
| CST401 · November 2024 (Regular) | 29 | 29 | 100.0% |
| CST401 · November 2025 (Regular) | 6 | 6 | 100.0% |
| CST402 · August 2024 (Supplementary) | 18 | 17 | 105.9% |
| CST402 · June 2023 (Regular) | 24 | 23 | 104.3% |
| CST402 · May 2024 (Regular) | 23 | 23 | 100.0% |
| CST402 · October 2023 (Supplementary) | 12 | 12 | 100.0% |
| CST402 · September 2025 (Supplementary) | 29 | 28 | 103.6% |
| CST402 · September 2026 (Supplementary) | 8 | 8 | 100.0% |
| CST413 · December 2022 (Regular) | 70 | 70 | 100.0% |
| CST413 · December 2023 (Regular) | 62 | 62 | 100.0% |
| CST413 · May 2023 (Supplementary) | 48 | 46 | 104.3% |
| CST413 · May 2024 (Supplementary) | 2 | 2 | 100.0% |
| CST413 · November 2024 (Regular) | 62 | 62 | 100.0% |
| CST413 · November 2025 (Regular) | 72 | 70 | 102.9% |
| CST423 · April 2025 (Supplementary) | 24 | 23 | 104.3% |
| CST423 · December 2023 (Regular) | 21 | 21 | 100.0% |
| CST423 · May 2024 (Supplementary) | 30 | 29 | 103.4% |
| CST423 · November 2024 (Regular) | 27 | 27 | 100.0% |
| CST426 · April 2025 (Regular) | 13 | 13 | 100.0% |
| CST428 · September 2025 (Supplementary) | 11 | 10 | 110.0% |
| CST428 · September 2026 (Supplementary) | 23 | 22 | 104.5% |
| CST433 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST433 · December 2023 (Regular) | 26 | 26 | 100.0% |
| CST433 · May 2023 (Supplementary) | 12 | 11 | 109.1% |
| CST433 · May 2024 (Supplementary) | 25 | 24 | 104.2% |
| CST433 · November 2024 (Regular) | 25 | 24 | 104.2% |
| CST438 · August 2024 (Supplementary) | 26 | 24 | 108.3% |
| CST438 · June 2023 (Regular) | 10 | 10 | 100.0% |
| CST438 · May 2024 (Regular) | 22 | 22 | 100.0% |
| CST438 · October 2023 (Supplementary) | 20 | 20 | 100.0% |
| CST444 · August 2024 (Supplementary) | 20 | 20 | 100.0% |
| CST444 · June 2023 (Regular) | 28 | 28 | 100.0% |
| CST444 · May 2024 (Regular) | 25 | 25 | 100.0% |
| CST444 · September 2026 (Supplementary) | 25 | 25 | 100.0% |
| CST454 · August 2024 (Supplementary) | 46 | 46 | 100.0% |
| CST454 · May 2024 (Regular) | 50 | 48 | 104.2% |
| CST458 · August 2024 (Supplementary) | 38 | 38 | 100.0% |
| CST458 · June 2023 (Regular) | 40 | 40 | 100.0% |
| CST458 · May 2024 (Regular) | 52 | 52 | 100.0% |
| CST463 · April 2025 (Supplementary) | 25 | 24 | 104.2% |
| CST463 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST463 · December 2023 (Regular) | 27 | 27 | 100.0% |
| CST463 · May 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST463 · May 2026 (Supplementary) | 20 | 19 | 105.3% |
| CST463 · November 2024 (Regular) | 17 | 17 | 100.0% |
| CST463 · November 2025 (Regular) | 4 | 4 | 100.0% |
| CST464 · August 2024 (Supplementary) | 13 | 14 | 92.9% |
| CST464 · June 2023 (Regular) | 28 | 28 | 100.0% |
| CST464 · May 2024 (Regular) | 29 | 29 | 100.0% |
| CST464 · October 2023 (Supplementary) | 26 | 26 | 100.0% |
| CST466 · June 2023 (Regular) | 19 | 19 | 100.0% |
| CST466 · May 2024 (Regular) | 24 | 24 | 100.0% |
| CST466 · October 2023 (Supplementary) | 12 | 12 | 100.0% |
| CST466 · September 2026 (Supplementary) | 24 | 24 | 100.0% |
| CST468 · May 2024 (Regular) | 32 | 32 | 100.0% |
| CST473 · April 2025 (Supplementary) | 23 | 21 | 109.5% |
| CST473 · December 2023 (Regular) | 21 | 20 | 105.0% |
| CST473 · May 2026 (Supplementary) | 26 | 25 | 104.0% |
| CST473 · November 2024 (Regular) | 26 | 26 | 100.0% |
| CST476 · June 2023 (Regular) | 54 | 54 | 100.0% |
| CST476 · May 2024 (Regular) | 34 | 34 | 100.0% |
| CST476 · October 2023 (Supplementary) | 48 | 46 | 104.3% |
| CY100 · April 2018 (Regular) | 174 | 174 | 100.0% |
| CY100 · December 2017 (Regular) | 0 | 138 | 0.0% |
| CY100 · December 2018 (Regular) | 0 | 66 | 0.0% |
| CY100 · December 2019 (Regular) | 66 | 174 | 37.9% |
| CY100 · May 2019 (Regular) | 0 | 138 | 0.0% |
| CYT100 · December 2019 (Regular) | 91 | 91 | 100.0% |
| CYT100 · December 2020 (Regular) | 168 | 168 | 100.0% |
| CYT100 · December 2021 (Regular) | 112 | 105 | 106.7% |
| CYT100 · December 2022 (Regular) | 196 | 196 | 100.0% |
| CYT100 · December 2023 (Regular) | 105 | 105 | 100.0% |
| CYT100 · July 2021 (Regular) | 147 | 147 | 100.0% |
| CYT100 · June 2022 (Regular) | 126 | 126 | 100.0% |
| CYT100 · June 2023 (Regular) | 77 | 77 | 100.0% |
| CYT100 · May 2024 (Regular) | 182 | 182 | 100.0% |
| CYT100 · May 2025 (Regular) | 140 | 140 | 100.0% |
| EC100 · April 2018 (Regular) | 0 | 72 | 0.0% |
| EC100 · December 2017 (Regular) | 0 | 174 | 0.0% |
| EC100 · December 2018 (Regular) | 0 | 102 | 0.0% |
| EC100 · May 2019 (Regular) | 0 | 108 | 0.0% |
| EC201 · April 2018 (Supplementary) | 18 | 15 | 120.0% |
| EC201 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EC201 · December 2018 (Regular) | 8 | 8 | 100.0% |
| EC201 · December 2019 (Regular) | 15 | 15 | 100.0% |
| EC201 · December 2020 (Supplementary) | 6 | 6 | 100.0% |
| EC201 · December 2022 (Supplementary) | 10 | 10 | 100.0% |
| EC201 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| EC201 · January 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC201 · June 2024 (Supplementary) | 10 | 10 | 100.0% |
| EC201 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| EC201 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| EC202 · April 2018 (Regular) | 15 | 15 | 100.0% |
| EC202 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC202 · December 2018 (Supplementary) | 6 | 6 | 100.0% |
| EC202 · January 2024 (Supplementary) | 22 | 21 | 104.8% |
| EC202 · June 2022 (Supplementary) | 25 | 25 | 100.0% |
| EC202 · May 2019 (Regular) | 21 | 21 | 100.0% |
| EC202 · May 2023 (Supplementary) | 11 | 11 | 100.0% |
| EC202 · May 2024 (Supplementary) | 21 | 20 | 105.0% |
| EC202 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| EC203 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| EC203 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EC203 · December 2018 (Regular) | 9 | 9 | 100.0% |
| EC203 · December 2019 (Regular) | 23 | 23 | 100.0% |
| EC203 · December 2020 (Supplementary) | 17 | 17 | 100.0% |
| EC203 · December 2022 (Supplementary) | 16 | 16 | 100.0% |
| EC203 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| EC203 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| EC203 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| EC203 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| EC203 · September 2020 (Supplementary) | 24 | 23 | 104.3% |
| EC204 · April 2018 (Regular) | 9 | 9 | 100.0% |
| EC204 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| EC204 · December 2018 (Supplementary) | 6 | 6 | 100.0% |
| EC204 · December 2019 (Supplementary) | 21 | 20 | 105.0% |
| EC204 · January 2024 (Supplementary) | 6 | 6 | 100.0% |
| EC204 · June 2022 (Supplementary) | 10 | 10 | 100.0% |
| EC204 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| EC204 · May 2024 (Supplementary) | 3 | 3 | 100.0% |
| EC204 · September 2020 (Supplementary) | 5 | 4 | 125.0% |
| EC205 · December 2017 (Regular) | 3 | 3 | 100.0% |
| EC205 · December 2018 (Regular) | 22 | 22 | 100.0% |
| EC205 · December 2019 (Regular) | 15 | 15 | 100.0% |
| EC205 · December 2020 (Supplementary) | 10 | 10 | 100.0% |
| EC205 · December 2022 (Supplementary) | 11 | 11 | 100.0% |
| EC205 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EC205 · June 2024 (Supplementary) | 8 | 7 | 114.3% |
| EC205 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| EC205 · September 2020 (Supplementary) | 5 | 4 | 125.0% |
| EC206 · April 2018 (Regular) | 20 | 20 | 100.0% |
| EC206 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC206 · December 2018 (Supplementary) | 10 | 10 | 100.0% |
| EC206 · December 2019 (Supplementary) | 4 | 4 | 100.0% |
| EC206 · January 2024 (Supplementary) | 6 | 6 | 100.0% |
| EC206 · June 2022 (Supplementary) | 19 | 19 | 100.0% |
| EC206 · May 2019 (Regular) | 4 | 4 | 100.0% |
| EC206 · May 2023 (Supplementary) | 19 | 19 | 100.0% |
| EC206 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · December 2017 (Regular) | 16 | 16 | 100.0% |
| EC207 · December 2018 (Regular) | 20 | 20 | 100.0% |
| EC207 · December 2019 (Regular) | 13 | 13 | 100.0% |
| EC207 · December 2020 (Supplementary) | 2 | 2 | 100.0% |
| EC207 · December 2022 (Supplementary) | 13 | 13 | 100.0% |
| EC207 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| EC207 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| EC207 · June 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · May 2019 (Supplementary) | 16 | 16 | 100.0% |
| EC207 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| EC208 · April 2018 (Regular) | 6 | 6 | 100.0% |
| EC208 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC208 · December 2018 (Supplementary) | 2 | 2 | 100.0% |
| EC208 · December 2019 (Supplementary) | 14 | 13 | 107.7% |
| EC208 · January 2024 (Supplementary) | 8 | 8 | 100.0% |
| EC208 · June 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC208 · May 2019 (Regular) | 8 | 8 | 100.0% |
| EC208 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| EC208 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| EC209 · December 2018 (Regular) | 30 | 30 | 100.0% |
| EC209 · December 2019 (Regular) | 38 | 38 | 100.0% |
| EC209 · December 2022 (Supplementary) | 20 | 20 | 100.0% |
| EC209 · December 2023 (Supplementary) | 40 | 38 | 105.3% |
| EC209 · Decembet 2020 (Supplementary) | 30 | 30 | 100.0% |
| EC209 · January 2022 (Supplementary) | 38 | 36 | 105.6% |
| EC209 · June 2024 (Supplementary) | 36 | 34 | 105.9% |
| EC209 · May 2019 (Supplementary) | 34 | 32 | 106.2% |
| EC209 · September 2020 (Supplementary) | 30 | 28 | 107.1% |
| EC212 · August 2021 (Supplementary) | 20 | 16 | 125.0% |
| EC212 · December 2019 (Supplementary) | 30 | 30 | 100.0% |
| EC212 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| EC212 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC212 · May 2019 (Regular) | 38 | 36 | 105.6% |
| EC212 · May 2023 (Supplementary) | 18 | 14 | 128.6% |
| EC212 · May 2024 (Supplementary) | 16 | 16 | 100.0% |
| EC212 · September 2020 (Supplementary) | 18 | 16 | 112.5% |
| EC301 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| EC301 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EC301 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EC301 · December 2019 (Regular) | 18 | 18 | 100.0% |
| EC301 · December 2020 (Regular) | 22 | 22 | 100.0% |
| EC301 · December 2023 (Supplementary) | 15 | 14 | 107.1% |
| EC301 · January 2022 (Supplementary) | 15 | 15 | 100.0% |
| EC301 · January 2023 (Supplementary) | 8 | 8 | 100.0% |
| EC301 · June 2024 (Regular) | 9 | 9 | 100.0% |
| EC301 · May 2019 (Regular) | 4 | 4 | 100.0% |
| EC301 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| EC302 · April 2018 (Regular) | 5 | 5 | 100.0% |
| EC302 · December 2019 (Supplementary) | 15 | 15 | 100.0% |
| EC302 · January 2024 (Supplementary) | 22 | 21 | 104.8% |
| EC302 · July 2021 (Regular) | 9 | 9 | 100.0% |
| EC302 · May 2019 (Regular) | 6 | 6 | 100.0% |
| EC302 · May 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC302 · May 2023 (Supplementary) | 15 | 14 | 107.1% |
| EC302 · May 2024 (Supplementary) | 12 | 8 | 150.0% |
| EC302 · September 2020 (Supplementary) | 11 | 10 | 110.0% |
| EC303 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| EC303 · December 2017 (Regular) | 7 | 7 | 100.0% |
| EC303 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EC303 · December 2019 (Regular) | 17 | 16 | 106.2% |
| EC303 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC303 · December 2023 (Supplementary) | 12 | 11 | 109.1% |
| EC303 · January 2023 (Supplementary) | 18 | 18 | 100.0% |
| EC303 · June 2024 (Supplementary) | 11 | 10 | 110.0% |
| EC303 · May 2019 (Supplementary) | 12 | 10 | 120.0% |
| EC303 · September 2020 (Supplementary) | 12 | 10 | 120.0% |
| EC304 · April 2018 (Regular) | 24 | 24 | 100.0% |
| EC304 · December 2019 (Supplementary) | 5 | 4 | 125.0% |
| EC304 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| EC304 · July 2021 (Regular) | 16 | 16 | 100.0% |
| EC304 · May 2019 (Regular) | 11 | 11 | 100.0% |
| EC304 · May 2022 (Supplementary) | 6 | 6 | 100.0% |
| EC304 · May 2023 (Supplementary) | 11 | 11 | 100.0% |
| EC304 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC304 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EC305 · April 2018 (Supplementary) | 21 | 21 | 100.0% |
| EC305 · December 2017 (Regular) | 18 | 18 | 100.0% |
| EC305 · December 2018 (Regular) | 17 | 17 | 100.0% |
| EC305 · December 2019 (Regular) | 5 | 5 | 100.0% |
| EC305 · December 2020 (Regular) | 20 | 20 | 100.0% |
| EC305 · December 2023 (Supplementary) | 2 | 2 | 100.0% |
| EC305 · January 2022 (Supplementary) | 16 | 15 | 106.7% |
| EC305 · January 2023 (Supplementary) | 19 | 17 | 111.8% |
| EC305 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| EC305 · May 2019 (Supplementary) | 5 | 5 | 100.0% |
| EC305 · September 2020 (Supplementary) | 17 | 17 | 100.0% |
| EC306 · April 2018 (Regular) | 14 | 14 | 100.0% |
| EC306 · December 2019 (Supplementary) | 2 | 2 | 100.0% |
| EC306 · January 2024 (Supplementary) | 21 | 20 | 105.0% |
| EC306 · July 2021 (Regular) | 5 | 5 | 100.0% |
| EC306 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EC306 · May 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC306 · May 2023 (Supplementary) | 10 | 10 | 100.0% |
| EC306 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC306 · September 2020 (Supplementary) | 4 | 3 | 133.3% |
| EC307 · April 2018 (Supplementary) | 18 | 18 | 100.0% |
| EC307 · December 2017 (Regular) | 22 | 22 | 100.0% |
| EC307 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EC307 · December 2019 (Regular) | 12 | 12 | 100.0% |
| EC307 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC307 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| EC307 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EC307 · January 2023 (Supplementary) | 13 | 13 | 100.0% |
| EC307 · June 2024 (Supplementary) | 10 | 10 | 100.0% |
| EC307 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| EC307 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| EC308 · April 2018 (Regular) | 14 | 14 | 100.0% |
| EC308 · December 2019 (Supplementary) | 17 | 17 | 100.0% |
| EC308 · January 2024 (Supplementary) | 19 | 19 | 100.0% |
| EC308 · July 2021 (Regular) | 14 | 14 | 100.0% |
| EC308 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EC308 · May 2022 (Supplementary) | 10 | 10 | 100.0% |
| EC308 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| EC308 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC308 · September 2020 (Supplementary) | 16 | 16 | 100.0% |
| EC312 · April 2018 (Regular) | 6 | 6 | 100.0% |
| EC312 · December 2019 (Supplementary) | 14 | 14 | 100.0% |
| EC312 · January 2024 (Supplementary) | 13 | 11 | 118.2% |
| EC312 · July 2021 (Regular) | 15 | 15 | 100.0% |
| EC312 · May 2019 (Regular) | 10 | 10 | 100.0% |
| EC312 · May 2022 (Supplementary) | 18 | 18 | 100.0% |
| EC312 · May 2023 (Supplementary) | 21 | 20 | 105.0% |
| EC312 · May 2024 (Supplementary) | 13 | 13 | 100.0% |
| EC312 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| EC352 · July 2021 (Regular) | 1 | 38 | 2.6% |
| EC352 · May 2023 (Regular) | 39 | 39 | 100.0% |
| EC360 · December 2020 (Regular) | 10 | 10 | 100.0% |
| EC360 · January 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC361 · December 2017 (Regular) | 1 | 1 | 100.0% |
| EC361 · December 2018 (Regular) | 7 | 7 | 100.0% |
| EC361 · December 2019 (Regular) | 8 | 8 | 100.0% |
| EC361 · September 2020 (Supplementary) | 16 | 15 | 106.7% |
| EC363 · December 2018 (Regular) | 15 | 15 | 100.0% |
| EC363 · December 2019 (Regular) | 7 | 7 | 100.0% |
| EC363 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EC363 · December 2023 (Supplementary) | 17 | 12 | 141.7% |
| EC363 · January 2022 (Supplementary) | 12 | 12 | 100.0% |
| EC363 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| EC363 · June 2024 (Supplementary) | 18 | 18 | 100.0% |
| EC363 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EC365 · April 2018 (Supplementary) | 10 | 9 | 111.1% |
| EC365 · December 2017 (Regular) | 17 | 17 | 100.0% |
| EC365 · December 2018 (Regular) | 11 | 11 | 100.0% |
| EC365 · December 2019 (Regular) | 15 | 15 | 100.0% |
| EC365 · December 2020 (Regular) | 9 | 9 | 100.0% |
| EC365 · December 2023 (Supplementary) | 5 | 6 | 83.3% |
| EC365 · January 2022 (Supplementary) | 13 | 13 | 100.0% |
| EC365 · January 2023 (Supplementary) | 13 | 13 | 100.0% |
| EC365 · June 2024 (Supplementary) | 16 | 16 | 100.0% |
| EC365 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| EC365 · September 2020 (Supplementary) | 10 | 9 | 111.1% |
| EC366 · July 2021 (Regular) | 2 | 2 | 100.0% |
| EC366 · June 2020 (Regular) | 3 | 3 | 100.0% |
| EC368 · April 2018 (Regular) | 5 | 5 | 100.0% |
| EC368 · December 2019 (Supplementary) | 15 | 15 | 100.0% |
| EC368 · July 2021 (Regular) | 8 | 8 | 100.0% |
| EC368 · June 2020 (Regular) | 13 | 13 | 100.0% |
| EC368 · May 2019 (Regular) | 17 | 17 | 100.0% |
| EC368 · May 2022 (Supplementary) | 15 | 13 | 115.4% |
| EC368 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EC370 · April 2018 (Regular) | 16 | 16 | 100.0% |
| EC370 · December 2019 (Supplementary) | 12 | 11 | 109.1% |
| EC370 · January 2023 (Supplementary) | 25 | 24 | 104.2% |
| EC370 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC370 · July 2021 (Regular) | 5 | 5 | 100.0% |
| EC370 · May 2019 (Regular) | 5 | 5 | 100.0% |
| EC370 · May 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC370 · May 2023 (Supplementary) | 20 | 19 | 105.3% |
| EC370 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| EC370 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EC401 · August 2021 (Supplementary) | 19 | 17 | 111.8% |
| EC401 · December 2018 (Regular) | 12 | 12 | 100.0% |
| EC401 · December 2019 (Regular) | 24 | 24 | 100.0% |
| EC401 · December 2021 (Regular) | 15 | 15 | 100.0% |
| EC401 · December 2023 (Supplementary) | 19 | 19 | 100.0% |
| EC401 · January 2022 (Supplementary) | 25 | 25 | 100.0% |
| EC401 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC401 · May 2019 (Supplementary) | 25 | 25 | 100.0% |
| EC401 · May 2024 (Supplementary) | 17 | 15 | 113.3% |
| EC401 · Sept 2020 (Supplementary) | 24 | 23 | 104.3% |
| EC402 · August 2021 (Supplementary) | 4 | 4 | 100.0% |
| EC402 · January 2024 (Supplementary) | 11 | 11 | 100.0% |
| EC402 · June 2022 (Regular) | 1 | 1 | 100.0% |
| EC402 · June 2023 (Supplementary) | 7 | 6 | 116.7% |
| EC402 · May 2019 (Regular) | 6 | 6 | 100.0% |
| EC402 · October 2019 (Supplementary) | 15 | 15 | 100.0% |
| EC402 · October 2022 (Supplementary) | 9 | 8 | 112.5% |
| EC402 · September 2020 (Supplementary) | 7 | 6 | 116.7% |
| EC403 · August 2021 (Supplementary) | 18 | 18 | 100.0% |
| EC403 · December 2018 (Regular) | 19 | 19 | 100.0% |
| EC403 · December 2019 (Regular) | 21 | 21 | 100.0% |
| EC403 · December 2020 (Regular) | 18 | 18 | 100.0% |
| EC403 · December 2021 (Regular) | 13 | 13 | 100.0% |
| EC403 · January 2023 (Supplementary) | 10 | 9 | 111.1% |
| EC403 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC403 · June 2024 (Supplementary) | 13 | 12 | 108.3% |
| EC403 · May 2019 (Supplementary) | 23 | 23 | 100.0% |
| EC403 · September 2020 (Supplementary) | 11 | 11 | 100.0% |
| EC404 · August 2021 (Supplementary) | 14 | 14 | 100.0% |
| EC404 · January 2024 (Supplementary) | 11 | 11 | 100.0% |
| EC404 · June 2023 (Supplementary) | 13 | 11 | 118.2% |
| EC404 · Jvrc 2022 (Regular) | 13 | 13 | 100.0% |
| EC404 · May 2019 (Regular) | 20 | 20 | 100.0% |
| EC404 · October 2019 (Supplementary) | 3 | 3 | 100.0% |
| EC404 · October 2022 (Supplementary) | 17 | 17 | 100.0% |
| EC404 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| EC405 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| EC405 · December 2018 (Regular) | 11 | 11 | 100.0% |
| EC405 · December 2019 (Regular) | 1 | 1 | 100.0% |
| EC405 · December 2020 (Regular) | 12 | 12 | 100.0% |
| EC405 · December 2021 (Regular) | 21 | 21 | 100.0% |
| EC405 · December 2023 (Supplementary) | 20 | 17 | 117.6% |
| EC405 · January 2023 (Supplementary) | 22 | 21 | 104.8% |
| EC405 · June 2024 (Supplementary) | 15 | 13 | 115.4% |
| EC405 · Lune 2022 (Supplementary) | 5 | 5 | 100.0% |
| EC405 · May 2019 (Supplementary) | 19 | 16 | 118.8% |
| EC405 · September 2020 (Supplementary) | 3 | 3 | 100.0% |
| EC407 · August 2021 (Supplementary) | 14 | 14 | 100.0% |
| EC407 · December 2018 (Regular) | 6 | 6 | 100.0% |
| EC407 · December 2019 (Regular) | 1 | 1 | 100.0% |
| EC407 · December 2020 (Regular) | 7 | 7 | 100.0% |
| EC407 · December 2021 (Regular) | 9 | 9 | 100.0% |
| EC407 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC407 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| EC407 · June 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC407 · May 2019 (Supplementary) | 11 | 11 | 100.0% |
| EC407 · May 2024 (Supplementary) | 7 | 7 | 100.0% |
| EC407 · September 2020 (Supplementary) | 1 | 1 | 100.0% |
| EC409 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EC409 · December 2019 (Regular) | 11 | 11 | 100.0% |
| EC409 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EC409 · December 2021 (Regular) | 13 | 13 | 100.0% |
| EC409 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC409 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| EC409 · June 2022 (Supplementary) | 8 | 8 | 100.0% |
| EC409 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| EC409 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC409 · September 2020 (Supplementary) | 13 | 12 | 108.3% |
| EC461 · August 2021 (Supplementary) | 18 | 18 | 100.0% |
| EC461 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EC461 · December 2019 (Regular) | 17 | 17 | 100.0% |
| EC461 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC461 · December 2021 (Regular) | 6 | 6 | 100.0% |
| EC461 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EC462 · May 2019 (Regular) | 10 | 10 | 100.0% |
| EC462 · October 2019 (Supplementary) | 14 | 14 | 100.0% |
| EC462 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EC463 · December 2020 (Regular) | 4 | 4 | 100.0% |
| EC467 · December 2020 (Regular) | 12 | 12 | 100.0% |
| EC468 · January 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC468 · June 2022 (Regular) | 9 | 9 | 100.0% |
| EC468 · June 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC468 · May 2019 (Regular) | 7 | 7 | 100.0% |
| EC468 · October 2019 (Supplementary) | 16 | 15 | 106.7% |
| EC468 · October 2022 (Supplementary) | 18 | 17 | 105.9% |
| EC469 · August 2021 (Supplementary) | 4 | 4 | 100.0% |
| EC469 · December 2018 (Regular) | 6 | 6 | 100.0% |
| EC469 · December 2019 (Regular) | 10 | 10 | 100.0% |
| EC469 · December 2020 (Regular) | 6 | 6 | 100.0% |
| EC469 · December 2021 (Regular) | 1 | 1 | 100.0% |
| EC469 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| EC469 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| EC469 · June 2022 (Supplementary) | 12 | 12 | 100.0% |
| EC469 · May 2019 (Supplementary) | 11 | 11 | 100.0% |
| EC469 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC469 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| EC482 · May 2019 (Regular) | 35 | 35 | 100.0% |
| EC482 · September 2020 (Supplementary) | 30 | 30 | 100.0% |
| ECT201 · December 2020 (Regular) | 60 | 60 | 100.0% |
| ECT201 · December 2021 (Regular) | 24 | 24 | 100.0% |
| ECT201 · December 2022 (Regular) | 32 | 32 | 100.0% |
| ECT201 · December 2023 (Supplementary) | 34 | 28 | 121.4% |
| ECT201 · December 2025 (Supplementary) | 40 | 40 | 100.0% |
| ECT201 · June 2026 (Supplementary) | 28 | 28 | 100.0% |
| ECT201 · May 2025 (Regular) | 66 | 66 | 100.0% |
| ECT201 · November 2024 (Regular) | 24 | 24 | 100.0% |
| ECT202 · April 2025 (Regular) | 32 | 32 | 100.0% |
| ECT202 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| ECT202 · January 2026 (Supplementary) | 23 | 23 | 100.0% |
| ECT202 · July 2021 (Regular) | 30 | 30 | 100.0% |
| ECT202 · June 2022 (Regular) | 15 | 15 | 100.0% |
| ECT202 · June 2023 (Regular) | 17 | 17 | 100.0% |
| ECT202 · June 2023 (Supplementary) | 11 | 8 | 137.5% |
| ECT202 · May 2024 (Regular) | 26 | 26 | 100.0% |
| ECT202 · May 2026 (Supplementary) | 32 | 29 | 110.3% |
| ECT203 · December 2020 (Regular) | 20 | 20 | 100.0% |
| ECT203 · December 2021 (Regular) | 28 | 28 | 100.0% |
| ECT203 · December 2022 (Regular) | 20 | 20 | 100.0% |
| ECT203 · December 2023 (Regular) | 24 | 24 | 100.0% |
| ECT203 · December 2025 (Supplementary) | 72 | 70 | 102.9% |
| ECT203 · June 2026 (Supplementary) | 32 | 32 | 100.0% |
| ECT203 · May 2025 (Regular) | 42 | 42 | 100.0% |
| ECT203 · November 2024 (Regular) | 38 | 38 | 100.0% |
| ECT204 · April 2025 (Regular) | 25 | 25 | 100.0% |
| ECT204 · December 2025 (Supplementary) | 26 | 26 | 100.0% |
| ECT204 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| ECT204 · July 2021 (Regular) | 15 | 15 | 100.0% |
| ECT204 · June 2022 (Regular) | 35 | 35 | 100.0% |
| ECT204 · June 2023 (Regular) | 25 | 25 | 100.0% |
| ECT204 · June 2023 (Supplementary) | 22 | 22 | 100.0% |
| ECT204 · May 2024 (Regular) | 25 | 25 | 100.0% |
| ECT204 · May 2026 (Supplementary) | 10 | 9 | 111.1% |
| ECT205 · December 2020 (Regular) | 16 | 16 | 100.0% |
| ECT205 · December 2021 (Regular) | 22 | 22 | 100.0% |
| ECT205 · December 2022 (Regular) | 40 | 40 | 100.0% |
| ECT205 · December 2023 (Regular) | 40 | 40 | 100.0% |
| ECT205 · December 2023 (Supplementary) | 42 | 42 | 100.0% |
| ECT205 · December 2025 (Supplementary) | 54 | 54 | 100.0% |
| ECT205 · May 2025 (Regular) | 34 | 34 | 100.0% |
| ECT205 · November 2024 (Regular) | 24 | 24 | 100.0% |
| ECT206 · April 2025 (Regular) | 30 | 30 | 100.0% |
| ECT206 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| ECT206 · January 2024 (Supplementary) | 9 | 9 | 100.0% |
| ECT206 · July 2021 (Regular) | 26 | 26 | 100.0% |
| ECT206 · June 2022 (Regular) | 26 | 26 | 100.0% |
| ECT206 · June 2023 (Regular) | 18 | 18 | 100.0% |
| ECT206 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| ECT206 · May 2024 (Regular) | 8 | 8 | 100.0% |
| ECT206 · May 2026 (Supplementary) | 29 | 29 | 100.0% |
| ECT281 · December 2020 (Regular) | 20 | 22 | 90.9% |
| ECT282 · July 2021 (Regular) | 6 | 7 | 85.7% |
| ECT283 · December 2021 (Regular) | 12 | 11 | 109.1% |
| ECT284 · June 2022 (Regular) | 22 | 25 | 88.0% |
| ECT292 · July 2021 (Regular) | 18 | 18 | 100.0% |
| ECT292 · June 2022 (Regular) | 21 | 21 | 100.0% |
| ECT292 · May 2025 (Regular) | 27 | 27 | 100.0% |
| ECT294 · June 2024 (Regular) | 9 | 11 | 81.8% |
| ECT301 · December 2021 (Regular) | 16 | 16 | 100.0% |
| ECT301 · December 2022 (Regular) | 23 | 23 | 100.0% |
| ECT301 · December 2023 (Regular) | 15 | 15 | 100.0% |
| ECT301 · June 2024 (Supplementary) | 25 | 24 | 104.2% |
| ECT301 · June 2026 (Supplementary) | 25 | 25 | 100.0% |
| ECT301 · May 2025 (Supplementary) | 28 | 27 | 103.7% |
| ECT301 · November 2024 (Regular) | 26 | 26 | 100.0% |
| ECT301 · November 2025 (Regular) | 29 | 29 | 100.0% |
| ECT302 · December 2025 (Supplementary) | 25 | 24 | 104.2% |
| ECT302 · January 2024 (Supplementary) | 26 | 26 | 100.0% |
| ECT302 · June 2022 (Regular) | 25 | 25 | 100.0% |
| ECT302 · June 2023 (Regular) | 29 | 29 | 100.0% |
| ECT302 · May 2023 (Supplementary) | 27 | 27 | 100.0% |
| ECT302 · May 2024 (Regular) | 23 | 23 | 100.0% |
| ECT303 · Dec 2022 (Regular) | 26 | 26 | 100.0% |
| ECT303 · December 2021 (Regular) | 10 | 10 | 100.0% |
| ECT303 · December 2023 (Regular) | 27 | 27 | 100.0% |
| ECT303 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT303 · June 2026 (Supplementary) | 33 | 31 | 106.5% |
| ECT303 · May 2025 (Supplementary) | 33 | 30 | 110.0% |
| ECT303 · November 2024 (Regular) | 27 | 27 | 100.0% |
| ECT303 · November 2025 (Regular) | 21 | 21 | 100.0% |
| ECT304 · December 2025 (Supplementary) | 21 | 20 | 105.0% |
| ECT304 · January 2024 (Supplementary) | 26 | 25 | 104.0% |
| ECT304 · June 2022 (Regular) | 16 | 16 | 100.0% |
| ECT304 · June 2023 (Regular) | 25 | 25 | 100.0% |
| ECT304 · May 2023 (Supplementary) | 28 | 28 | 100.0% |
| ECT304 · May 2024 (Regular) | 26 | 26 | 100.0% |
| ECT305 · December 2021 (Regular) | 38 | 38 | 100.0% |
| ECT305 · December 2022 (Regular) | 48 | 48 | 100.0% |
| ECT305 · December 2023 (Regular) | 26 | 26 | 100.0% |
| ECT305 · June 2026 (Supplementary) | 46 | 40 | 115.0% |
| ECT305 · May 2025 (Regular) | 42 | 42 | 100.0% |
| ECT305 · November 2024 (Regular) | 22 | 22 | 100.0% |
| ECT305 · November 2025 (Regular) | 58 | 58 | 100.0% |
| ECT306 · April 2025 (Regular) | 29 | 29 | 100.0% |
| ECT306 · December 2025 (Supplementary) | 25 | 25 | 100.0% |
| ECT306 · January 2024 (Supplementary) | 33 | 25 | 132.0% |
| ECT306 · June 2022 (Regular) | 25 | 25 | 100.0% |
| ECT306 · June 2023 (Regular) | 23 | 23 | 100.0% |
| ECT306 · May 2023 (Supplementary) | 33 | 28 | 117.9% |
| ECT306 · May 2024 (Regular) | 21 | 21 | 100.0% |
| ECT307 · December 2021 (Regular) | 16 | 16 | 100.0% |
| ECT307 · December 2022 (Regular) | 25 | 25 | 100.0% |
| ECT307 · December 2023 (Regular) | 13 | 13 | 100.0% |
| ECT307 · June 2026 (Supplementary) | 19 | 19 | 100.0% |
| ECT307 · May 2025 (Supplementary) | 23 | 23 | 100.0% |
| ECT307 · November 2024 (Regular) | 10 | 10 | 100.0% |
| ECT307 · November 2025 (Regular) | 9 | 9 | 100.0% |
| ECT312 · April 2025 (Regular) | 30 | 30 | 100.0% |
| ECT312 · Decembe 1202 (Supplementary) | 14 | 13 | 107.7% |
| ECT322 · April 2025 (Regular) | 29 | 29 | 100.0% |
| ECT322 · December 2025 (Supplementary) | 20 | 20 | 100.0% |
| ECT322 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ECT322 · June 2022 (Regular) | 21 | 21 | 100.0% |
| ECT322 · June 2023 (Regular) | 21 | 21 | 100.0% |
| ECT322 · May 2023 (Supplementary) | 14 | 13 | 107.7% |
| ECT342 · April 2026 (Regular) | 10 | 10 | 100.0% |
| ECT352 · April 2025 (Regular) | 32 | 32 | 100.0% |
| ECT352 · December 2025 (Supplementary) | 20 | 20 | 100.0% |
| ECT352 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ECT352 · June 2022 (Regular) | 14 | 14 | 100.0% |
| ECT352 · June 2023 (Regular) | 23 | 23 | 100.0% |
| ECT352 · May 2023 (Supplementary) | 19 | 18 | 105.6% |
| ECT352 · May 2024 (Regular) | 27 | 27 | 100.0% |
| ECT393 · December 2022 (Regular) | 23 | 25 | 92.0% |
| ECT401 · April 2025 (Supplementary) | 26 | 25 | 104.0% |
| ECT401 · December 2022 (Regular) | 26 | 26 | 100.0% |
| ECT401 · December 2023 (Regular) | 25 | 25 | 100.0% |
| ECT401 · May 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT401 · May 2026 (Supplementary) | 21 | 18 | 116.7% |
| ECT401 · November 2024 (Regular) | 25 | 25 | 100.0% |
| ECT401 · November 2025 (Regular) | 29 | 29 | 100.0% |
| ECT402 · August 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT402 · June 2023 (Regular) | 13 | 13 | 100.0% |
| ECT402 · May 2024 (Regular) | 22 | 22 | 100.0% |
| ECT402 · October 2023 (Supplementary) | 17 | 17 | 100.0% |
| ECT402 · September 2026 (Supplementary) | 24 | 24 | 100.0% |
| ECT413 · December 2023 (Regular) | 23 | 23 | 100.0% |
| ECT413 · May 2024 (Supplementary) | 16 | 15 | 106.7% |
| ECT413 · November 2024 (Regular) | 26 | 26 | 100.0% |
| ECT414 · August 2024 (Supplementary) | 22 | 21 | 104.8% |
| ECT414 · May 2024 (Regular) | 25 | 25 | 100.0% |
| ECT414 · September 2026 (Supplementary) | 23 | 22 | 104.5% |
| ECT423 · Decembet 2022 (Regular) | 21 | 23 | 91.3% |
| ECT434 · June 2023 (Regular) | 13 | 13 | 100.0% |
| ECT434 · October 2023 (Supplementary) | 20 | 20 | 100.0% |
| ECT443 · April 2025 (Supplementary) | 23 | 22 | 104.5% |
| ECT443 · May 2026 (Supplementary) | 26 | 25 | 104.0% |
| ECT443 · November 2024 (Regular) | 24 | 24 | 100.0% |
| ECT456 · April 2026 (Regular) | 16 | 16 | 100.0% |
| ECT456 · June 2023 (Regular) | 15 | 15 | 100.0% |
| ECT456 · May 2024 (Regular) | 9 | 9 | 100.0% |
| ECT456 · October 2023 (Supplementary) | 21 | 21 | 100.0% |
| ECT456 · September 2025 (Supplementary) | 4 | 4 | 100.0% |
| ECT456 · September 2026 (Supplementary) | 19 | 18 | 105.6% |
| ECT458 · May 2024 (Regular) | 22 | 22 | 100.0% |
| ECT468 · April 2026 (Regular) | 24 | 24 | 100.0% |
| ECT468 · August 2024 (Supplementary) | 21 | 20 | 105.0% |
| ECT468 · June 2023 (Regular) | 24 | 24 | 100.0% |
| ECT468 · May 2024 (Regular) | 22 | 22 | 100.0% |
| ECT468 · September 2026 (Supplementary) | 21 | 21 | 100.0% |
| EE100 · April 2018 (Regular) | 0 | 108 | 0.0% |
| EE100 · December 2017 (Regular) | 120 | 120 | 100.0% |
| EE100 · December 2018 (Regular) | 66 | 66 | 100.0% |
| EE100 · May 2019 (Regular) | 54 | 132 | 40.9% |
| EE201 · April 2018 (Supplementary) | 9 | 8 | 112.5% |
| EE201 · December 2017 (Regular) | 10 | 10 | 100.0% |
| EE201 · December 2018 (Regular) | 16 | 16 | 100.0% |
| EE201 · December 2019 (Regular) | 13 | 13 | 100.0% |
| EE201 · December 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE201 · December 2022 (Supplementary) | 3 | 2 | 150.0% |
| EE201 · December 2023 (Supplementary) | 10 | 11 | 90.9% |
| EE201 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EE201 · May 2019 (Supplementary) | 11 | 9 | 122.2% |
| EE201 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EE202 · April 2018 (Regular) | 17 | 17 | 100.0% |
| EE202 · August 2021 (Supplementary) | 21 | 21 | 100.0% |
| EE202 · December 2018 (Supplementary) | 22 | 21 | 104.8% |
| EE202 · December 2019 (Supplementary) | 19 | 19 | 100.0% |
| EE202 · May 2019 (Regular) | 7 | 7 | 100.0% |
| EE202 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| EE203 · April 2018 (Supplementary) | 5 | 5 | 100.0% |
| EE203 · December 2017 (Regular) | 19 | 19 | 100.0% |
| EE203 · December 2018 (Regular) | 21 | 21 | 100.0% |
| EE203 · December 2019 (Regular) | 12 | 12 | 100.0% |
| EE203 · December 2020 (Supplementary) | 18 | 18 | 100.0% |
| EE203 · December 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE203 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| EE203 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| EE203 · May 2019 (Supplementary) | 22 | 23 | 95.7% |
| EE203 · September 2020 (Supplementary) | 24 | 23 | 104.3% |
| EE204 · April 2018 (Regular) | 13 | 13 | 100.0% |
| EE204 · August 2021 (Supplementary) | 17 | 16 | 106.2% |
| EE204 · December 2018 (Supplementary) | 17 | 16 | 106.2% |
| EE204 · December 2019 (Supplementary) | 20 | 20 | 100.0% |
| EE204 · June 2022 (Supplementary) | 8 | 8 | 100.0% |
| EE204 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| EE205 · April 2018 (Supplementary) | 13 | 13 | 100.0% |
| EE205 · December 2017 (Regular) | 7 | 7 | 100.0% |
| EE205 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EE205 · December 2019 (Regular) | 11 | 11 | 100.0% |
| EE205 · December 2020 (Supplementary) | 18 | 17 | 105.9% |
| EE205 · December 2022 (Supplementary) | 19 | 19 | 100.0% |
| EE205 · December 2023 (Supplementary) | 16 | 16 | 100.0% |
| EE205 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EE205 · May 2019 (Supplementary) | 13 | 12 | 108.3% |
| EE205 · September 2020 (Supplementary) | 16 | 15 | 106.7% |
| EE206 · April 2018 (Regular) | 13 | 13 | 100.0% |
| EE206 · August 2021 (Supplementary) | 21 | 20 | 105.0% |
| EE206 · December 2018 (Supplementary) | 21 | 17 | 123.5% |
| EE206 · December 2019 (Supplementary) | 16 | 16 | 100.0% |
| EE206 · June 2022 (Supplementary) | 16 | 15 | 106.7% |
| EE206 · May 2019 (Regular) | 14 | 14 | 100.0% |
| EE206 · September 2020 (Supplementary) | 21 | 19 | 110.5% |
| EE207 · April 2018 (Supplementary) | 21 | 21 | 100.0% |
| EE207 · December 2017 (Regular) | 22 | 22 | 100.0% |
| EE207 · December 2018 (Regular) | 11 | 11 | 100.0% |
| EE207 · December 2019 (Regular) | 8 | 8 | 100.0% |
| EE207 · December 2020 (Supplementary) | 19 | 18 | 105.6% |
| EE207 · December 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE207 · December 2023 (Supplementary) | 20 | 20 | 100.0% |
| EE207 · January 2022 (Supplementary) | 14 | 12 | 116.7% |
| EE207 · June 2024 (Supplementary) | 14 | 14 | 100.0% |
| EE207 · May 2019 (Supplementary) | 22 | 19 | 115.8% |
| EE207 · September 2020 (Supplementary) | 14 | 13 | 107.7% |
| EE208 · April 2018 (Regular) | 30 | 30 | 100.0% |
| EE208 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| EE208 · December 2018 (Supplementary) | 13 | 13 | 100.0% |
| EE208 · December 2019 (Supplementary) | 11 | 10 | 110.0% |
| EE208 · June 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE208 · May 2019 (Regular) | 16 | 16 | 100.0% |
| EE208 · September 2020 (Supplementary) | 9 | 8 | 112.5% |
| EE209 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EE209 · December 2019 (Regular) | 20 | 20 | 100.0% |
| EE209 · December 2022 (Supplementary) | 38 | 34 | 111.8% |
| EE209 · December 2023 (Supplementary) | 28 | 26 | 107.7% |
| EE209 · June 2024 (Supplementary) | 20 | 20 | 100.0% |
| EE209 · September 2020 (Supplementary) | 30 | 28 | 107.1% |
| EE301 · April 2018 (Supplementary) | 28 | 28 | 100.0% |
| EE301 · December 2017 (Regular) | 27 | 27 | 100.0% |
| EE301 · December 2018 (Regular) | 19 | 19 | 100.0% |
| EE301 · December 2019 (Regular) | 23 | 23 | 100.0% |
| EE301 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EE301 · January 2022 (Supplementary) | 21 | 19 | 110.5% |
| EE301 · January 2023 (Supplementary) | 25 | 25 | 100.0% |
| EE301 · May 2019 (Regular) | 16 | 16 | 100.0% |
| EE301 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| EE302 · April 2018 (Regular) | 13 | 13 | 100.0% |
| EE302 · December 2019 (Supplementary) | 13 | 12 | 108.3% |
| EE302 · January 2024 (Supplementary) | 16 | 16 | 100.0% |
| EE302 · July 2021 (Regular) | 10 | 9 | 111.1% |
| EE302 · May 2019 (Regular) | 6 | 6 | 100.0% |
| EE302 · May 2022 (Supplementary) | 14 | 13 | 107.7% |
| EE302 · May 2023 (Supplementary) | 22 | 22 | 100.0% |
| EE302 · May 2024 (Supplementary) | 9 | 9 | 100.0% |
| EE302 · September 2020 (Supplementary) | 26 | 25 | 104.0% |
| EE303 · April 2018 (Supplementary) | 11 | 10 | 110.0% |
| EE303 · December 2017 (Regular) | 19 | 19 | 100.0% |
| EE303 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EE303 · December 2019 (Regular) | 10 | 10 | 100.0% |
| EE303 · December 2020 (Regular) | 18 | 18 | 100.0% |
| EE303 · December 2023 (Supplementary) | 9 | 8 | 112.5% |
| EE303 · January 2023 (Supplementary) | 11 | 11 | 100.0% |
| EE303 · May 2019 (Supplementary) | 14 | 13 | 107.7% |
| EE303 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| EE304 · April 2018 (Regular) | 12 | 12 | 100.0% |
| EE304 · December 2019 (Supplementary) | 14 | 14 | 100.0% |
| EE304 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| EE304 · July 2021 (Regular) | 8 | 8 | 100.0% |
| EE304 · May 2019 (Regular) | 10 | 9 | 111.1% |
| EE304 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| EE304 · May 2024 (Supplementary) | 16 | 16 | 100.0% |
| EE304 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE305 · April 2018 (Supplementary) | 26 | 25 | 104.0% |
| EE305 · December 2017 (Regular) | 10 | 10 | 100.0% |
| EE305 · December 2018 (Regular) | 24 | 24 | 100.0% |
| EE305 · December 2019 (Regular) | 12 | 12 | 100.0% |
| EE305 · December 2020 (Regular) | 24 | 24 | 100.0% |
| EE305 · December 2023 (Supplementary) | 16 | 15 | 106.7% |
| EE305 · January 2022 (Supplementary) | 14 | 14 | 100.0% |
| EE305 · January 2023 (Supplementary) | 22 | 22 | 100.0% |
| EE305 · June 2024 (Supplementary) | 23 | 22 | 104.5% |
| EE305 · May 2019 (Supplementary) | 26 | 26 | 100.0% |
| EE305 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| EE306 · April 2018 (Regular) | 14 | 14 | 100.0% |
| EE306 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| EE306 · January 2024 (Supplementary) | 20 | 18 | 111.1% |
| EE306 · July 2021 (Regular) | 16 | 16 | 100.0% |
| EE306 · May 2019 (Regular) | 11 | 11 | 100.0% |
| EE306 · May 2022 (Supplementary) | 17 | 16 | 106.2% |
| EE306 · May 2023 (Supplementary) | 17 | 17 | 100.0% |
| EE306 · September 2020 (Supplementary) | 21 | 20 | 105.0% |
| EE307 · April 2018 (Supplementary) | 20 | 18 | 111.1% |
| EE307 · December 2017 (Regular) | 19 | 19 | 100.0% |
| EE307 · December 2018 (Regular) | 12 | 12 | 100.0% |
| EE307 · December 2019 (Regular) | 12 | 12 | 100.0% |
| EE307 · December 2020 (Regular) | 13 | 13 | 100.0% |
| EE307 · December 2023 (Supplementary) | 17 | 17 | 100.0% |
| EE307 · January 2022 (Supplementary) | 10 | 10 | 100.0% |
| EE307 · January 2023 (Supplementary) | 15 | 15 | 100.0% |
| EE307 · June 2024 (Supplementary) | 12 | 12 | 100.0% |
| EE307 · May 2019 (Supplementary) | 9 | 8 | 112.5% |
| EE307 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE308 · April 2018 (Regular) | 12 | 11 | 109.1% |
| EE308 · December 2019 (Supplementary) | 19 | 19 | 100.0% |
| EE308 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| EE308 · July 2021 (Regular) | 23 | 23 | 100.0% |
| EE308 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EE308 · May 2022 (Supplementary) | 17 | 17 | 100.0% |
| EE308 · May 2023 (Supplementary) | 24 | 23 | 104.3% |
| EE308 · May 2024 (Supplementary) | 22 | 21 | 104.8% |
| EE308 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| EE309 · April 2018 (Supplementary) | 16 | 15 | 106.7% |
| EE309 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EE309 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EE309 · December 2019 (Regular) | 14 | 14 | 100.0% |
| EE309 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EE309 · December 2023 (Supplementary) | 15 | 14 | 107.1% |
| EE309 · January 2022 (Supplementary) | 12 | 11 | 109.1% |
| EE309 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| EE309 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| EE309 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| EE311 · April 2018 (Supplementary) | 64 | 64 | 100.0% |
| EE311 · December 2017 (Regular) | 42 | 42 | 100.0% |
| EE311 · December 2018 (Regular) | 38 | 38 | 100.0% |
| EE311 · December 2019 (Regular) | 8 | 8 | 100.0% |
| EE311 · December 2020 (Regular) | 54 | 54 | 100.0% |
| EE311 · December 2023 (Supplementary) | 48 | 48 | 100.0% |
| EE311 · January 2022 (Supplementary) | 6 | 6 | 100.0% |
| EE311 · January 2023 (Supplementary) | 16 | 16 | 100.0% |
| EE311 · June 2024 (Supplementary) | 30 | 30 | 100.0% |
| EE311 · May 2019 (Supplementary) | 32 | 32 | 100.0% |
| EE311 · September 2020 (Supplementary) | 24 | 24 | 100.0% |
| EE352 · December 2019 (Regular) | 9 | 9 | 100.0% |
| EE352 · July 2021 (Regular) | 38 | 38 | 100.0% |
| EE352 · May 2019 (Regular) | 49 | 49 | 100.0% |
| EE365 · December 2018 (Regular) | 17 | 17 | 100.0% |
| EE365 · September 2020 (Supplementary) | 12 | 11 | 109.1% |
| EE366 · April 2018 (Regular) | 19 | 19 | 100.0% |
| EE366 · December 2019 (Supplementary) | 17 | 16 | 106.2% |
| EE366 · July 2021 (Regular) | 22 | 22 | 100.0% |
| EE366 · June 2020 (Regular) | 18 | 18 | 100.0% |
| EE366 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EE366 · May 2022 (Supplementary) | 20 | 20 | 100.0% |
| EE366 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EE367 · April 2018 (Supplementary) | 19 | 19 | 100.0% |
| EE367 · December 2017 (Regular) | 14 | 14 | 100.0% |
| EE367 · December 2018 (Regular) | 16 | 16 | 100.0% |
| EE367 · December 2020 (Regular) | 20 | 20 | 100.0% |
| EE367 · January 2022 (Supplementary) | 12 | 11 | 109.1% |
| EE367 · January 2023 (Supplementary) | 18 | 18 | 100.0% |
| EE367 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| EE367 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE369 · December 2017 (Regular) | 13 | 13 | 100.0% |
| EE369 · December 2019 (Regular) | 13 | 13 | 100.0% |
| EE369 · December 2020 (Regular) | 17 | 16 | 106.2% |
| EE369 · January 2022 (Supplementary) | 14 | 10 | 140.0% |
| EE369 · January 2023 (Supplementary) | 15 | 14 | 107.1% |
| EE369 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EE372 · April 2018 (Regular) | 44 | 44 | 100.0% |
| EE372 · December 2019 (Supplementary) | 16 | 16 | 100.0% |
| EE372 · July 2021 (Regular) | 32 | 32 | 100.0% |
| EE372 · June 2020 (Regular) | 20 | 20 | 100.0% |
| EE372 · May 2019 (Regular) | 28 | 28 | 100.0% |
| EE372 · May 2022 (Supplementary) | 16 | 12 | 133.3% |
| EE372 · September 2020 (Supplementary) | 28 | 26 | 107.7% |
| EE401 · August 2021 (Supplementary) | 22 | 20 | 110.0% |
| EE401 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EE401 · December 2019 (Regular) | 21 | 21 | 100.0% |
| EE401 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EE401 · December 2021 (Regular) | 15 | 15 | 100.0% |
| EE401 · December 2023 (Supplementary) | 17 | 17 | 100.0% |
| EE401 · January 2023 (Supplementary) | 22 | 22 | 100.0% |
| EE401 · June 2022 (Supplementary) | 22 | 21 | 104.8% |
| EE401 · June 2024 (Supplementary) | 14 | 12 | 116.7% |
| EE401 · May 2019 (Supplementary) | 21 | 21 | 100.0% |
| EE401 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EE402 · August 2021 (Supplementary) | 20 | 19 | 105.3% |
| EE402 · June 2022 (Regular) | 20 | 20 | 100.0% |
| EE402 · June 2023 (Supplementary) | 11 | 11 | 100.0% |
| EE402 · May 2019 (Regular) | 12 | 12 | 100.0% |
| EE402 · October 2019 (Supplementary) | 15 | 15 | 100.0% |
| EE402 · October 2022 (Supplementary) | 21 | 20 | 105.0% |
| EE402 · September 2020 (Supplementary) | 20 | 19 | 105.3% |
| EE403 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EE403 · December 2019 (Regular) | 16 | 16 | 100.0% |
| EE403 · December 2021 (Regular) | 14 | 14 | 100.0% |
| EE403 · January 2023 (Supplementary) | 15 | 15 | 100.0% |
| EE403 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EE403 · May 2019 (Supplementary) | 20 | 18 | 111.1% |
| EE403 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EE404 · August 2021 (Supplementary) | 9 | 8 | 112.5% |
| EE404 · January 2024 (Supplementary) | 19 | 18 | 105.6% |
| EE404 · June 2022 (Regular) | 14 | 14 | 100.0% |
| EE404 · June 2023 (Supplementary) | 22 | 19 | 115.8% |
| EE404 · May 2019 (Regular) | 18 | 18 | 100.0% |
| EE404 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| EE404 · October 2019 (Supplementary) | 16 | 16 | 100.0% |
| EE404 · October 2022 (Supplementary) | 8 | 8 | 100.0% |
| EE404 · September 2020 (Supplementary) | 9 | 8 | 112.5% |
| EE405 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| EE405 · December 2018 (Regular) | 14 | 13 | 107.7% |
| EE405 · December 2019 (Regular) | 9 | 8 | 112.5% |
| EE405 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EE405 · December 2021 (Regular) | 10 | 10 | 100.0% |
| EE405 · January 2023 (Supplementary) | 8 | 8 | 100.0% |
| EE405 · June 2022 (Supplementary) | 23 | 22 | 104.5% |
| EE405 · May 2019 (Supplementary) | 26 | 26 | 100.0% |
| EE405 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| EE407 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| EE407 · December 2018 (Regular) | 16 | 16 | 100.0% |
| EE407 · December 2019 (Regular) | 17 | 17 | 100.0% |
| EE407 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EE407 · December 2021 (Regular) | 14 | 13 | 107.7% |
| EE407 · December 2023 (Supplementary) | 9 | 7 | 128.6% |
| EE407 · January 2023 (Supplementary) | 13 | 12 | 108.3% |
| EE407 · June 2022 (Supplementary) | 11 | 11 | 100.0% |
| EE407 · May 2019 (Supplementary) | 15 | 15 | 100.0% |
| EE407 · May 2024 (Supplementary) | 9 | 9 | 100.0% |
| EE407 · September 2020 (Supplementary) | 11 | 9 | 122.2% |
| EE409 · December 2019 (Regular) | 17 | 17 | 100.0% |
| EE409 · December 2020 (Regular) | 15 | 15 | 100.0% |
| EE409 · December 2021 (Regular) | 19 | 19 | 100.0% |
| EE409 · December 2023 (Supplementary) | 15 | 10 | 150.0% |
| EE409 · January 2023 (Supplementary) | 22 | 20 | 110.0% |
| EE409 · June 2022 (Supplementary) | 8 | 8 | 100.0% |
| EE409 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| EE409 · May 2024 (Supplementary) | 20 | 19 | 105.3% |
| EE409 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE465 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EE465 · December 2019 (Regular) | 7 | 7 | 100.0% |
| EE465 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EE465 · December 2021 (Regular) | 8 | 8 | 100.0% |
| EE465 · December 2023 (Supplementary) | 17 | 17 | 100.0% |
| EE465 · January 2023 (Supplementary) | 19 | 19 | 100.0% |
| EE465 · June 2022 (Supplementary) | 14 | 12 | 116.7% |
| EE465 · May 2019 (Supplementary) | 15 | 14 | 107.1% |
| EE465 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| EE465 · September 2020 (Supplementary) | 15 | 13 | 115.4% |
| EE469 · August 2021 (Supplementary) | 22 | 21 | 104.8% |
| EE469 · December 2018 (Regular) | 13 | 13 | 100.0% |
| EE469 · December 2019 (Regular) | 23 | 23 | 100.0% |
| EE469 · December 2020 (Regular) | 17 | 16 | 106.2% |
| EE469 · December 2021 (Regular) | 17 | 17 | 100.0% |
| EE469 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| EE469 · June 2022 (Supplementary) | 16 | 16 | 100.0% |
| EE469 · September 2020 (Supplementary) | 18 | 17 | 105.9% |
| EE474 · August 2021 (Supplementary) | 21 | 21 | 100.0% |
| EE474 · Jlune 2022 (Regular) | 9 | 9 | 100.0% |
| EE474 · June 2023 (Supplementary) | 11 | 11 | 100.0% |
| EE474 · May 2019 (Regular) | 13 | 12 | 108.3% |
| EE474 · October 2019 (Supplementary) | 10 | 9 | 111.1% |
| EE474 · October 2022 (Supplementary) | 13 | 11 | 118.2% |
| EE474 · September 2020 (Supplementary) | 10 | 7 | 142.9% |
| EET201 · December 2020 (Regular) | 10 | 10 | 100.0% |
| EET201 · December 2021 (Regular) | 26 | 26 | 100.0% |
| EET201 · December 2022 (Regular) | 23 | 23 | 100.0% |
| EET201 · December 2023 (Regular) | 21 | 21 | 100.0% |
| EET201 · December 2023 (Supplementary) | 24 | 23 | 104.3% |
| EET201 · December 2025 (Supplementary) | 25 | 25 | 100.0% |
| EET201 · June 2026 (Supplementary) | 25 | 25 | 100.0% |
| EET201 · May 2025 (Regular) | 21 | 21 | 100.0% |
| EET201 · November 2024 (Regular) | 9 | 9 | 100.0% |
| EET202 · April 2025 (Regular) | 12 | 12 | 100.0% |
| EET202 · December 2025 (Supplementary) | 26 | 26 | 100.0% |
| EET202 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| EET202 · July 2021 (Regular) | 24 | 24 | 100.0% |
| EET202 · June 2022 (Regular) | 27 | 27 | 100.0% |
| EET202 · June 2023 (Regular) | 17 | 17 | 100.0% |
| EET202 · June 2023 (Supplementary) | 21 | 20 | 105.0% |
| EET202 · May 2024 (Regular) | 12 | 12 | 100.0% |
| EET202 · May 2026 (Supplementary) | 27 | 26 | 103.8% |
| EET203 · December 2020 (Regular) | 11 | 11 | 100.0% |
| EET203 · December 2021 (Regular) | 9 | 9 | 100.0% |
| EET203 · December 2022 (Regular) | 15 | 15 | 100.0% |
| EET203 · December 2023 (Regular) | 16 | 16 | 100.0% |
| EET203 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| EET203 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| EET203 · May 2025 (Regular) | 29 | 29 | 100.0% |
| EET203 · November 2024 (Regular) | 9 | 9 | 100.0% |
| EET204 · April 2025 (Regular) | 28 | 28 | 100.0% |
| EET204 · January 2024 (Supplementary) | 28 | 27 | 103.7% |
| EET204 · January 2026 (Supplementary) | 22 | 22 | 100.0% |
| EET204 · July 2021 (Regular) | 23 | 23 | 100.0% |
| EET204 · June 2022 (Regular) | 27 | 27 | 100.0% |
| EET204 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET204 · June 2023 (Supplementary) | 22 | 20 | 110.0% |
| EET204 · May 2024 (Regular) | 11 | 11 | 100.0% |
| EET205 · December 2020 (Regular) | 14 | 14 | 100.0% |
| EET205 · December 2021 (Regular) | 27 | 27 | 100.0% |
| EET205 · December 2022 (Regular) | 16 | 16 | 100.0% |
| EET205 · December 2023 (Regular) | 12 | 12 | 100.0% |
| EET205 · December 2023 (Supplementary) | 16 | 16 | 100.0% |
| EET205 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| EET205 · June 2026 (Supplementary) | 27 | 25 | 108.0% |
| EET205 · May 2025 (Regular) | 11 | 11 | 100.0% |
| EET205 · November 2024 (Regular) | 12 | 12 | 100.0% |
| EET206 · April 2025 (Regular) | 10 | 10 | 100.0% |
| EET206 · December 2025 (Supplementary) | 19 | 16 | 118.8% |
| EET206 · January 2024 (Supplementary) | 23 | 22 | 104.5% |
| EET206 · July 2021 (Regular) | 11 | 10 | 110.0% |
| EET206 · June 2022 (Regular) | 16 | 16 | 100.0% |
| EET206 · June 2023 (Regular) | 8 | 7 | 114.3% |
| EET206 · June 2023 (Supplementary) | 19 | 19 | 100.0% |
| EET206 · May 2024 (Regular) | 14 | 14 | 100.0% |
| EET206 · May 2026 (Supplementary) | 23 | 22 | 104.5% |
| EET283 · December 2020 (Regular) | 10 | 11 | 90.9% |
| EET283 · December 2021 (Regular) | 24 | 27 | 88.9% |
| EET284 · July 2021 (Regular) | 24 | 25 | 96.0% |
| EET284 · June 2022 (Regular) | 22 | 23 | 95.7% |
| EET292 · July 2021 (Regular) | 0 | 10 | 0.0% |
| EET292 · June 2022 (Regular) | 18 | 24 | 75.0% |
| EET292 · June 2023 (Regular) | 0 | 12 | 0.0% |
| EET292 · May 2025 (Regular) | 6 | 29 | 20.7% |
| EET301 · December 2021 (Regular) | 10 | 10 | 100.0% |
| EET301 · December 2022 (Regular) | 28 | 28 | 100.0% |
| EET301 · December 2023 (Regular) | 16 | 16 | 100.0% |
| EET301 · June 2024 (Supplementary) | 24 | 24 | 100.0% |
| EET301 · June 2026 (Supplementary) | 27 | 26 | 103.8% |
| EET301 · May 2025 (Supplementary) | 20 | 20 | 100.0% |
| EET301 · November 2024 (Regular) | 29 | 28 | 103.6% |
| EET301 · November 2025 (Regular) | 31 | 31 | 100.0% |
| EET302 · December 2025 (Supplementary) | 16 | 16 | 100.0% |
| EET302 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| EET302 · June 2022 (Regular) | 22 | 22 | 100.0% |
| EET302 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET302 · May 2023 (Supplementary) | 27 | 24 | 112.5% |
| EET302 · May 2024 (Regular) | 23 | 23 | 100.0% |
| EET303 · December 2021 (Regular) | 24 | 24 | 100.0% |
| EET303 · December 2022 (Regular) | 24 | 24 | 100.0% |
| EET303 · Decemqer 2023 (Regular) | 10 | 10 | 100.0% |
| EET303 · June 2024 (Supplementary) | 22 | 22 | 100.0% |
| EET303 · June 2026 (Supplementary) | 25 | 25 | 100.0% |
| EET303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| EET303 · November 2024 (Regular) | 20 | 20 | 100.0% |
| EET303 · November 2025 (Regular) | 29 | 29 | 100.0% |
| EET304 · December 2025 (Supplementary) | 25 | 25 | 100.0% |
| EET304 · Jarnary 2024 (Supplementary) | 21 | 20 | 105.0% |
| EET304 · June 2022 (Regular) | 16 | 16 | 100.0% |
| EET304 · June 2023 (Regular) | 38 | 38 | 100.0% |
| EET304 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| EET304 · May 2024 (Regular) | 22 | 22 | 100.0% |
| EET305 · December 2021 (Regular) | 23 | 23 | 100.0% |
| EET305 · December 2022 (Regular) | 23 | 23 | 100.0% |
| EET305 · December 2023 (Regular) | 24 | 24 | 100.0% |
| EET305 · June 2026 (Supplementary) | 24 | 24 | 100.0% |
| EET305 · May 2025 (Regular) | 30 | 30 | 100.0% |
| EET305 · November 2024 (Regular) | 14 | 14 | 100.0% |
| EET305 · November 2025 (Regular) | 15 | 15 | 100.0% |
| EET306 · April 2025 (Regular) | 32 | 32 | 100.0% |
| EET306 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| EET306 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| EET306 · June 2022 (Regular) | 17 | 17 | 100.0% |
| EET306 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET306 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| EET306 · May 2024 (Regular) | 21 | 21 | 100.0% |
| EET307 · December 2021 (Regular) | 26 | 26 | 100.0% |
| EET307 · December 2022 (Regular) | 17 | 17 | 100.0% |
| EET307 · December 2023 (Regular) | 20 | 20 | 100.0% |
| EET307 · June 2026 (Supplementary) | 27 | 22 | 122.7% |
| EET307 · May 2025 (Supplementary) | 27 | 26 | 103.8% |
| EET307 · November 2024 (Regular) | 22 | 22 | 100.0% |
| EET312 · April 2025 (Regular) | 30 | 30 | 100.0% |
| EET312 · December 2025 (Supplementary) | 20 | 18 | 111.1% |
| EET312 · June 2022 (Regular) | 21 | 21 | 100.0% |
| EET312 · June 2023 (Regular) | 22 | 22 | 100.0% |
| EET312 · May 2023 (Supplementary) | 21 | 20 | 105.0% |
| EET312 · May 2024 (Regular) | 13 | 13 | 100.0% |
| EET322 · April 2025 (Regular) | 30 | 30 | 100.0% |
| EET322 · December 2025 (Supplementary) | 22 | 22 | 100.0% |
| EET322 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET352 · April 2026 (Regular) | 12 | 12 | 100.0% |
| EET396 · June 2022 (Regular) | 22 | 22 | 100.0% |
| EET401 · April 2025 (Supplementary) | 21 | 20 | 105.0% |
| EET401 · December 2022 (Regular) | 22 | 22 | 100.0% |
| EET401 · December 2023 (Regular) | 22 | 22 | 100.0% |
| EET401 · May 2023 (Supplementary) | 27 | 27 | 100.0% |
| EET401 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| EET401 · May 2026 (Supplementary) | 28 | 27 | 103.7% |
| EET401 · November 2024 (Regular) | 18 | 18 | 100.0% |
| EET401 · November 2025 (Regular) | 33 | 33 | 100.0% |
| EET402 · June 2023 (Regular) | 28 | 28 | 100.0% |
| EET402 · May 2024 (Regular) | 27 | 27 | 100.0% |
| EET402 · September 2025 (Supplementary) | 20 | 19 | 105.3% |
| EET402 · September 2026 (Supplementary) | 21 | 20 | 105.0% |
| EET413 · December 2022 (Regular) | 17 | 17 | 100.0% |
| EET413 · December 2023 (Regular) | 20 | 20 | 100.0% |
| EET413 · May 2023 (Supplementary) | 14 | 14 | 100.0% |
| EET413 · May 2024 (Supplementary) | 29 | 28 | 103.6% |
| EET418 · August 2024 (Supplementary) | 25 | 22 | 113.6% |
| EET418 · June 2023 (Regular) | 18 | 18 | 100.0% |
| EET418 · May 2024 (Regular) | 21 | 21 | 100.0% |
| EET418042502 · September 2026 (Supplementary) | 18 | 18 | 100.0% |
| EET424 · June 2023 (Regular) | 26 | 26 | 100.0% |
| EET424 · May 2024 (Regular) | 28 | 28 | 100.0% |
| EET424 · October 2023 (Supplementary) | 24 | 24 | 100.0% |
| EET424 · September 2026 (Supplementary) | 21 | 19 | 110.5% |
| EET425 · September 2025 (Supplementary) | 24 | 24 | 100.0% |
| EET426 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET426 · May 2024 (Regular) | 27 | 27 | 100.0% |
| EET426 · September 2025 (Supplementary) | 20 | 19 | 105.3% |
| EET426 · September 2026 (Supplementary) | 12 | 11 | 109.1% |
| EET463 · April 2025 (Supplementary) | 25 | 25 | 100.0% |
| EET463 · December 2023 (Regular) | 18 | 18 | 100.0% |
| EET463 · May 2024 (Supplementary) | 28 | 27 | 103.7% |
| EET463 · May 2026 (Supplementary) | 14 | 14 | 100.0% |
| EET463 · November 2024 (Regular) | 15 | 15 | 100.0% |
| EET463 · November 2025 (Regular) | 30 | 30 | 100.0% |
| EST100 · December 2019 (Regular) | 75 | 75 | 100.0% |
| EST100 · December 2020 (Regular) | 60 | 60 | 100.0% |
| EST100 · December 2021 (Regular) | 45 | 45 | 100.0% |
| EST100 · December 2022 (Regular) | 55 | 55 | 100.0% |
| EST100 · December 2023 (Regular) | 75 | 75 | 100.0% |
| EST100 · June 2022 (Regular) | 65 | 65 | 100.0% |
| EST100 · June 2023 (Regular) | 70 | 70 | 100.0% |
| EST100 · Lujy 2021 (Regular) | 85 | 85 | 100.0% |
| EST100 · May 2024 (Regular) | 60 | 60 | 100.0% |
| EST100 · May 2025 (Regular) | 85 | 85 | 100.0% |
| EST102 · July 2021 (Regular) | 80 | 80 | 100.0% |
| EST102 · June 2022 (Regular) | 44 | 48 | 91.7% |
| EST102 · June 2023 (Regular) | 40 | 40 | 100.0% |
| EST102 · May 2024 (Regular) | 68 | 68 | 100.0% |
| EST103 · July 2021 (Regular) | 14 | 15 | 93.3% |
| EST120 · December 2019 (Regular) | 84 | 84 | 100.0% |
| EST120 · December 2020 (Regular) | 102 | 102 | 100.0% |
| EST120 · December 2021 (Regular) | 114 | 114 | 100.0% |
| EST120 · December 2022 (Regular) | 120 | 120 | 100.0% |
| EST120 · December 2023 (Regular) | 96 | 96 | 100.0% |
| EST120 · July 2021 (Regular) | 90 | 90 | 100.0% |
| EST120 · June 2022 (Regular) | 54 | 54 | 100.0% |
| EST120 · June 2023 (Regular) | 72 | 72 | 100.0% |
| EST120 · May 2024 (Regular) | 114 | 114 | 100.0% |
| EST120 · May 2025 (Regular) | 90 | 90 | 100.0% |
| EST130 · December 2019 (Regular) | 50 | 50 | 100.0% |
| EST130 · December 2020 (Regular) | 80 | 80 | 100.0% |
| EST130 · December 2021 (Regular) | 85 | 85 | 100.0% |
| EST130 · December 2022 (Regular) | 95 | 95 | 100.0% |
| EST130 · December 2023 (Regular) | 55 | 55 | 100.0% |
| EST130 · June 2022 (Regular) | 50 | 50 | 100.0% |
| EST130 · June 2023 (Regular) | 135 | 135 | 100.0% |
| EST130 · May 2024 (Regular) | 65 | 65 | 100.0% |
| EST130 · May 2025 (Regular) | 95 | 95 | 100.0% |
| EST200 · April 2025 (Regular) | 70 | 70 | 100.0% |
| EST200 · December 2020 (Regular) | 126 | 126 | 100.0% |
| EST200 · December 2021 (Regular) | 119 | 119 | 100.0% |
| EST200 · December 2022 (Regular) | 126 | 126 | 100.0% |
| EST200 · December 2023 (Regular) | 105 | 105 | 100.0% |
| EST200 · December 2023 (Supplementary) | 147 | 147 | 100.0% |
| EST200 · December 2025 (Supplementary) | 140 | 140 | 100.0% |
| EST200 · January 2024 (Supplementary) | 126 | 119 | 105.9% |
| EST200 · January 2026 (Supplementary) | 154 | 147 | 104.8% |
| EST200 · July 2021 (Regular) | 105 | 105 | 100.0% |
| EST200 · June 2023 (Regular) | 119 | 119 | 100.0% |
| EST200 · June 2023 (Supplementary) | 105 | 91 | 115.4% |
| EST200 · June 2026 (Supplementary) | 133 | 133 | 100.0% |
| EST200 · May 2024 (Regular) | 70 | 70 | 100.0% |
| EST200 · May 2025 (Supplementary) | 133 | 133 | 100.0% |
| EST200 · November 2024 (Regular) | 119 | 119 | 100.0% |
| GAEST305 · May 2026 (Supplementary) | 8 | 8 | 100.0% |
| GAEST305 · November 2025 (Regular) | 5 | 5 | 100.0% |
| GAMAT101 · December 2024 (Regular) | 0 | 10 | 0.0% |
| GAMAT101 · May 2025 (Regular) | 0 | 20 | 0.0% |
| GAMAT201 · May 2025 (Regular) | 4 | 6 | 66.7% |
| GAMAT301 · May 2026 (Supplementary) | 9 | 9 | 100.0% |
| GAPHT121 · December 2024 (Regular) | 0 | 14 | 0.0% |
| GAPHT121 · May 2025 (Regular) | 0 | 44 | 0.0% |
| GBEST213 · May 2025 (Regular) | 0 | 11 | 0.0% |
| GBPHT121 · December 2024 (Regular) | 0 | 7 | 0.0% |
| GCCYT122 · May 2025 (Regular) | 0 | 24 | 0.0% |
| GCEST103 · December 2024 (Regular) | 0 | 10 | 0.0% |
| GCEST103 · May 2025 (Regular) | 0 | 12 | 0.0% |
| GNEST305 · May 2026 (Supplementary) | 8 | 8 | 100.0% |
| GNEST305 · November 2025 (Regular) | 23 | 23 | 100.0% |
| GXCYT122 · December 2024 (Regular) | 0 | 14 | 0.0% |
| GXCYT122 · May 2025 (Regular) | 0 | 46 | 0.0% |
| GXEST203 · May 2025 (Regular) | 0 | 17 | 0.0% |
| GXEST204 · May 2025 (Regular) | 0 | 19 | 0.0% |
| GYMAT101 · December 2024 (Regular) | 0 | 10 | 0.0% |
| GYMAT101 · May 2025 (Regular) | 0 | 12 | 0.0% |
| GYMAT201 · May 2025 (Regular) | 0 | 11 | 0.0% |
| GYMAT301 · May 2026 (Supplementary) | 7 | 6 | 116.7% |
| GZPHT121 · December 2024 (Regular) | 0 | 9 | 0.0% |
| HS200 · April 2018 (Regular) | 115 | 115 | 100.0% |
| HS200 · August 2021 (Supplementary) | 20 | 20 | 100.0% |
| HS200 · December 2017 (Regular) | 35 | 35 | 100.0% |
| HS200 · December 2018 (Regular) | 65 | 60 | 108.3% |
| HS200 · December 2019 (Regular) | 110 | 110 | 100.0% |
| HS200 · December 2019 (Supplementary) | 100 | 95 | 105.3% |
| HS200 · December 2020 (Supplementary) | 115 | 110 | 104.5% |
| HS200 · December 2022 (Supplementary) | 100 | 90 | 111.1% |
| HS200 · December 2023 (Supplementary) | 75 | 60 | 125.0% |
| HS200 · January 2022 (Supplementary) | 65 | 70 | 92.9% |
| HS200 · January 2024 (Supplementary) | 75 | 70 | 107.1% |
| HS200 · June 2022 (Supplementary) | 85 | 70 | 121.4% |
| HS200 · June 2024 (Supplementary) | 85 | 85 | 100.0% |
| HS200 · May 2019 (Regular) | 70 | 70 | 100.0% |
| HS200 · May 2019 (Supplementary) | 120 | 110 | 109.1% |
| HS200 · May 2023 (Supplementary) | 105 | 95 | 110.5% |
| HS200 · May 2024 (Supplementary) | 145 | 120 | 120.8% |
| HS200 · September 2020 (Supplementary) | 65 | 55 | 118.2% |
| HS210 · April 2018 (Regular) | 36 | 36 | 100.0% |
| HS210 · December 2017 (Regular) | 42 | 42 | 100.0% |
| HS210 · December 2018 (Regular) | 24 | 24 | 100.0% |
| HS210 · December 2019 (Regular) | 30 | 30 | 100.0% |
| HS210 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| HS210 · December 2023 (Supplementary) | 6 | 6 | 100.0% |
| HS210 · June 2022 (Supplementary) | 6 | 6 | 100.0% |
| HS210 · May 2019 (Regular) | 12 | 12 | 100.0% |
| HS210 · May 2019 (Supplementary) | 42 | 42 | 100.0% |
| HS210 · September 2020 (Supplementary) | 30 | 30 | 100.0% |
| HS300 · April 2018 (Regular) | 12 | 12 | 100.0% |
| HS300 · December 2017 (Regular) | 126 | 126 | 100.0% |
| HS300 · December 2018 (Regular) | 12 | 12 | 100.0% |
| HS300 · December 2019 (Regular) | 6 | 6 | 100.0% |
| HS300 · December 2019 (Supplementary) | 24 | 24 | 100.0% |
| HS300 · December 2020 (Regular) | 78 | 78 | 100.0% |
| HS300 · December 2023 (Supplementary) | 24 | 24 | 100.0% |
| HS300 · January 2022 (Supplementary) | 120 | 120 | 100.0% |
| HS300 · January 2023 (Supplementary) | 96 | 96 | 100.0% |
| HS300 · January 2024 (Supplementary) | 210 | 198 | 106.1% |
| HS300 · July 2021 (Regular) | 24 | 24 | 100.0% |
| HS300 · May 2019 (Supplementary) | 108 | 102 | 105.9% |
| HS300 · May 2022 (Supplementary) | 24 | 24 | 100.0% |
| HS300 · May 2023 (Supplementary) | 12 | 12 | 100.0% |
| HS300 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| HS300 · September 2020 (Supplementary) | 30 | 30 | 100.0% |
| HUN101 · December 2019 (Regular) | 70 | 70 | 100.0% |
| HUN101 · December 2021 (Regular) | 49 | 49 | 100.0% |
| HUN101 · December 2022 (Regular) | 42 | 42 | 100.0% |
| HUN101 · December 2023 (Regular) | 42 | 42 | 100.0% |
| HUN102 · July 2021 (Regular) | 15 | 18 | 83.3% |
| HUN102 · June 2022 (Regular) | 15 | 27 | 55.6% |
| HUN102 · June 2023 (Regular) | 12 | 24 | 50.0% |
| HUN102 · May 2024 (Regular) | 24 | 27 | 88.9% |
| HUT200 · April 2025 (Regular) | 77 | 77 | 100.0% |
| HUT200 · December 2020 (Regular) | 42 | 42 | 100.0% |
| HUT200 · December 2021 (Regular) | 91 | 84 | 108.3% |
| HUT200 · December 2022 (Regular) | 70 | 63 | 111.1% |
| HUT200 · December 2023 (Regular) | 70 | 70 | 100.0% |
| HUT200 · December 2023 (Supplementary) | 133 | 126 | 105.6% |
| HUT200 · December 2025 (Supplementary) | 140 | 140 | 100.0% |
| HUT200 · January 2024 (Supplementary) | 98 | 63 | 155.6% |
| HUT200 · July 2021 (Regular) | 70 | 70 | 100.0% |
| HUT200 · June 2022 (Regular) | 112 | 112 | 100.0% |
| HUT200 · June 2023 (Regular) | 84 | 84 | 100.0% |
| HUT200 · June 2023 (Supplementary) | 70 | 63 | 111.1% |
| HUT200 · June 2026 (Supplementary) | 140 | 140 | 100.0% |
| HUT200 · May 2024 (Regular) | 42 | 42 | 100.0% |
| HUT200 · May 2025 (Supplementary) | 77 | 77 | 100.0% |
| HUT200 · November 2024 (Regular) | 49 | 49 | 100.0% |
| HUT300 · April 2025 (Regular) | 112 | 112 | 100.0% |
| HUT300 · December 2021 (Regular) | 84 | 80 | 105.0% |
| HUT300 · December 2022 (Regular) | 96 | 96 | 100.0% |
| HUT300 · December 2023 (Regular) | 96 | 92 | 104.3% |
| HUT300 · December 2025 (Supplementary) | 104 | 100 | 104.0% |
| HUT300 · January 2024 (Supplementary) | 88 | 84 | 104.8% |
| HUT300 · June 2022 (Regular) | 72 | 72 | 100.0% |
| HUT300 · June 2023 (Regular) | 92 | 92 | 100.0% |
| HUT300 · June 2026 (Supplementary) | 76 | 60 | 126.7% |
| HUT300 · May 2023 (Supplementary) | 92 | 84 | 109.5% |
| HUT300 · May 2024 (Regular) | 84 | 84 | 100.0% |
| HUT300 · May 2025 (Regular) | 112 | 112 | 100.0% |
| HUT300 · November 2024 (Regular) | 92 | 92 | 100.0% |
| HUT300 · November 2025 (Regular) | 104 | 104 | 100.0% |
| HUT310 · April 2025 (Regular) | 84 | 84 | 100.0% |
| HUT310 · December 2022 (Regular) | 39 | 36 | 108.3% |
| HUT310 · December 2023 (Regular) | 48 | 48 | 100.0% |
| HUT310 · December 2025 (Supplementary) | 69 | 57 | 121.1% |
| HUT310 · January 2024 (Supplementary) | 33 | 33 | 100.0% |
| HUT310 · June 2022 (Regular) | 60 | 60 | 100.0% |
| HUT310 · June 2023 (Regular) | 54 | 54 | 100.0% |
| HUT310 · June 2026 (Supplementary) | 84 | 51 | 164.7% |
| HUT310 · May 2023 (Supplementary) | 66 | 66 | 100.0% |
| HUT310 · May 2024 (Regular) | 60 | 60 | 100.0% |
| HUT310 · May 2025 (Regular) | 81 | 81 | 100.0% |
| HUT310 · November 2024 (Regular) | 63 | 63 | 100.0% |
| HUT310 · November 2025 (Regular) | 87 | 87 | 100.0% |
| IC302 · July 2021 (Regular) | 13 | 13 | 100.0% |
| IC304 · July 2021 (Regular) | 5 | 5 | 100.0% |
| IC306 · July 2021 (Regular) | 7 | 7 | 100.0% |
| IC308 · July 2021 (Regular) | 14 | 14 | 100.0% |
| IC352 · July 2021 (Regular) | 44 | 44 | 100.0% |
| IC364 · July 2021 (Regular) | 7 | 7 | 100.0% |
| IC401 · December 2021 (Regular) | 14 | 14 | 100.0% |
| IC403 · December 2021 (Regular) | 1 | 1 | 100.0% |
| IC405 · December 2021 (Regular) | 11 | 11 | 100.0% |
| IC407 · December 2021 (Regular) | 10 | 10 | 100.0% |
| IC409 · December 2021 (Regular) | 13 | 13 | 100.0% |
| IC463 · December 2021 (Regular) | 13 | 13 | 100.0% |
| ICT281 · December 2020 (Regular) | 8 | 10 | 80.0% |
| IE306 · December 2019 (Supplementary) | 26 | 21 | 123.8% |
| IE306 · December 2021 (Supplementary) | 2 | 2 | 100.0% |
| IE306 · May 2019 (Supplementary) | 6 | 6 | 100.0% |
| IE306 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| ITT202 · July 2021 (Regular) | 26 | 26 | 100.0% |
| ITT203 · December 2020 (Regular) | 21 | 22 | 95.5% |
| ITT204 · July 2021 (Regular) | 22 | 28 | 78.6% |
| ITT206 · July 2021 (Regular) | 16 | 17 | 94.1% |
| MA101 · December 2018 (Regular) | 18 | 18 | 100.0% |
| MA101 · May 2019 (Regular) | 18 | 18 | 100.0% |
| MA102 · April 2018 (Regular) | 6 | 138 | 4.3% |
| MA102 · July 2018 (Regular) | 90 | 138 | 65.2% |
| MA102 · May 2019 (Regular) | 0 | 138 | 0.0% |
| MA201 · April 2018 (Supplementary) | 78 | 72 | 108.3% |
| MA201 · December 2017 (Regular) | 30 | 30 | 100.0% |
| MA201 · December 2018 (Regular) | 54 | 54 | 100.0% |
| MA201 · December 2019 (Regular) | 48 | 48 | 100.0% |
| MA201 · December 2020 (Supplementary) | 48 | 48 | 100.0% |
| MA201 · December 2022 (Supplementary) | 42 | 42 | 100.0% |
| MA201 · December 2023 (Supplementary) | 84 | 78 | 107.7% |
| MA201 · January 2022 (Supplementary) | 36 | 36 | 100.0% |
| MA201 · June 2024 (Supplementary) | 66 | 54 | 122.2% |
| MA201 · May 2019 (Supplementary) | 48 | 48 | 100.0% |
| MA201 · September 2020 (Supplementary) | 54 | 54 | 100.0% |
| MA202 · April 2018 (Regular) | 133 | 133 | 100.0% |
| MA202 · August 2021 (Supplementary) | 119 | 119 | 100.0% |
| MA202 · December 2018 (Supplementary) | 147 | 140 | 105.0% |
| MA202 · December 2019 (Supplementary) | 168 | 168 | 100.0% |
| MA202 · January 2024 (Supplementary) | 35 | 28 | 125.0% |
| MA202 · June 2022 (Supplementary) | 147 | 140 | 105.0% |
| MA202 · May 2019 (Regular) | 119 | 119 | 100.0% |
| MA202 · May 2023 (Supplementary) | 49 | 49 | 100.0% |
| MA202 · May 2024 (Supplementary) | 140 | 126 | 111.1% |
| MA202 · September 2020 (Supplementary) | 126 | 119 | 105.9% |
| MA204 · April 2018 (Regular) | 100 | 100 | 100.0% |
| MA204 · December 2018 (Supplementary) | 100 | 84 | 119.0% |
| MA204 · December 2019 (Supplementary) | 64 | 64 | 100.0% |
| MA204 · January 2024 (Supplementary) | 56 | 56 | 100.0% |
| MA204 · June 2022 (Supplementary) | 76 | 76 | 100.0% |
| MA204 · May 2019 (Regular) | 72 | 72 | 100.0% |
| MA204 · May 2023 (Supplementary) | 68 | 68 | 100.0% |
| MA204 · May 2024 (Supplementary) | 48 | 48 | 100.0% |
| MA204 · September 2020 (Supplementary) | 68 | 68 | 100.0% |
| MA205 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| MAT101 · December 2019 (Regular) | 168 | 168 | 100.0% |
| MAT101 · December 2020 (Regular) | 128 | 128 | 100.0% |
| MAT101 · December 2021 (Regular) | 104 | 104 | 100.0% |
| MAT101 · December 2022 (Regular) | 224 | 224 | 100.0% |
| MAT101 · December 2023 (Regular) | 160 | 160 | 100.0% |
| MAT102 · July 2021 (Regular) | 75 | 75 | 100.0% |
| MAT102 · June 2022 (Regular) | 100 | 100 | 100.0% |
| MAT102 · June 2023 (Regular) | 95 | 95 | 100.0% |
| MAT102 · May 2024 (Regular) | 35 | 35 | 100.0% |
| MAT201 · December 2020 (Regular) | 68 | 68 | 100.0% |
| MAT201 · December 2021 (Regular) | 56 | 56 | 100.0% |
| MAT201 · December 2022 (Regular) | 64 | 64 | 100.0% |
| MAT201 · December 2023 (Regular) | 40 | 40 | 100.0% |
| MAT201 · December 2025 (Supplementary) | 60 | 60 | 100.0% |
| MAT201 · June 2026 (Supplementary) | 64 | 56 | 114.3% |
| MAT201 · May 2025 (Regular) | 36 | 36 | 100.0% |
| MAT201 · November 2024 (Regular) | 32 | 32 | 100.0% |
| MAT202 · December 2025 (Supplementary) | 81 | 72 | 112.5% |
| MAT202 · January 2024 (Supplementary) | 39 | 36 | 108.3% |
| MAT202 · July 2021 (Regular) | 72 | 72 | 100.0% |
| MAT202 · June 2022 (Regular) | 30 | 30 | 100.0% |
| MAT202 · June 2023 (Supplementary) | 90 | 90 | 100.0% |
| MAT202 · Lune 2023 (Regular) | 60 | 60 | 100.0% |
| MAT202 · May 2024 (Regular) | 84 | 84 | 100.0% |
| MAT202 · May 2026 (Supplementary) | 39 | 36 | 108.3% |
| MAT203 · December 2020 (Regular) | 36 | 36 | 100.0% |
| MAT203 · December 2021 (Regular) | 44 | 44 | 100.0% |
| MAT203 · December 2022 (Regular) | 48 | 48 | 100.0% |
| MAT203 · December 2023 (Regular) | 0 | 0 | n/a |
| MAT203 · December 2025 (Supplementary) | 60 | 60 | 100.0% |
| MAT203 · June 2026 (Supplementary) | 72 | 64 | 112.5% |
| MAT203 · May 2025 (Regular) | 40 | 40 | 100.0% |
| MAT203 · November 2024 (Regular) | 40 | 36 | 111.1% |
| MAT204 · January 2024 (Supplementary) | 108 | 104 | 103.8% |
| MAT204 · January 2026 (Supplementary) | 88 | 84 | 104.8% |
| MAT204 · July 2021 (Regular) | 88 | 88 | 100.0% |
| MAT204 · June 2022 (Regular) | 96 | 96 | 100.0% |
| MAT204 · June 2023 (Regular) | 72 | 72 | 100.0% |
| MAT204 · June 2023 (Supplementary) | 56 | 52 | 107.7% |
| MAT204 · May 2024 (Regular) | 100 | 100 | 100.0% |
| MAT204 · May 2026 (Supplementary) | 120 | 116 | 103.4% |
| MAT206 · December 2025 (Supplementary) | 80 | 76 | 105.3% |
| MAT206 · January 2024 (Supplementary) | 72 | 72 | 100.0% |
| MAT206 · July 2021 (Regular) | 64 | 64 | 100.0% |
| MAT206 · June 2022 (Regular) | 80 | 80 | 100.0% |
| MAT206 · June 2023 (Regular) | 52 | 52 | 100.0% |
| MAT206 · June 2023 (Supplementary) | 60 | 60 | 100.0% |
| MAT206 · May 2024 (Regular) | 88 | 88 | 100.0% |
| MAT206 · May 2026 (Supplementary) | 100 | 104 | 96.2% |
| MAT208 · July 2021 (Regular) | 13 | 17 | 76.5% |
| MAT236 · January 2024 (Supplementary) | 35 | 33 | 106.1% |
| MAT236 · June 2022 (Regular) | 19 | 19 | 100.0% |
| MAT236 · June 2023 (Regular) | 28 | 28 | 100.0% |
| MAT236 · June 2023 (Supplementary) | 29 | 27 | 107.4% |
| MAT236 · May 2024 (Regular) | 31 | 30 | 103.3% |
| MAT256 · January 2024 (Supplementary) | 94 | 76 | 123.7% |
| MAT256 · January 2026 (Supplementary) | 58 | 56 | 103.6% |
| MAT256 · June 2022 (Regular) | 22 | 22 | 100.0% |
| MAT256 · June 2023 (Regular) | 52 | 52 | 100.0% |
| MAT256 · June 2023 (Supplementary) | 42 | 42 | 100.0% |
| MAT256 · May 2024 (Regular) | 52 | 52 | 100.0% |
| MAT256 · May 2026 (Supplementary) | 90 | 64 | 140.6% |
| MAT266 · May 2026 (Supplementary) | 3 | 3 | 100.0% |
| MAT382 · April 2026 (Regular) | 10 | 11 | 90.9% |
| MCN201 · December 2021 (Regular) | 56 | 56 | 100.0% |
| MCN201 · December 2022 (Regular) | 52 | 52 | 100.0% |
| MCN201 · December 2023 (Regular) | 44 | 44 | 100.0% |
| MCN201 · December 2023 (Supplementary) | 88 | 68 | 129.4% |
| MCN201 · December 2025 (Supplementary) | 84 | 84 | 100.0% |
| MCN201 · June 2026 (Supplementary) | 76 | 76 | 100.0% |
| MCN201 · May 2025 (Supplementary) | 72 | 52 | 138.5% |
| MCN201 · November 2024 (Regular) | 60 | 60 | 100.0% |
| MCN202 · April 2025 (Regular) | 84 | 84 | 100.0% |
| MCN202 · January 2024 (Supplementary) | 84 | 81 | 103.7% |
| MCN202 · January 2026 (Supplementary) | 63 | 60 | 105.0% |
| MCN202 · July 2021 (Regular) | 42 | 39 | 107.7% |
| MCN202 · June 2022 (Regular) | 27 | 27 | 100.0% |
| MCN202 · June 2023 (Regular) | 69 | 69 | 100.0% |
| MCN202 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| MCN202 · May 2024 (Regular) | 57 | 57 | 100.0% |
| MCN202 · May 2026 (Supplementary) | 27 | 27 | 100.0% |
| MCN301 · Dbeember 2021 (Regular) | 96 | 96 | 100.0% |
| MCN301 · December 2022 (Regular) | 68 | 68 | 100.0% |
| MCN301 · December 2023 (Regular) | 36 | 36 | 100.0% |
| MCN301 · June 2026 (Supplementary) | 48 | 48 | 100.0% |
| MCN301 · May 2025 (Regular) | 112 | 112 | 100.0% |
| MCN301 · November 2024 (Regular) | 48 | 48 | 100.0% |
| MCN401 · April 2025 (Supplementary) | 23 | 23 | 100.0% |
| MCN401 · December 2022 (Regular) | 25 | 25 | 100.0% |
| MCN401 · December 2023 (Regular) | 20 | 20 | 100.0% |
| MCN401 · May 2023 (Supplementary) | 16 | 15 | 106.7% |
| MCN401 · May 2024 (Supplementary) | 16 | 15 | 106.7% |
| MCN401 · May 2026 (Supplementary) | 20 | 19 | 105.3% |
| MCN401 · November 2024 (Regular) | 18 | 18 | 100.0% |
| ME100 · April 2018 (Regular) | 0 | 42 | 0.0% |
| ME100 · December 2017 (Regular) | 0 | 18 | 0.0% |
| ME100 · December 2018 (Regular) | 0 | 72 | 0.0% |
| ME100 · May 2019 (Regular) | 0 | 96 | 0.0% |
| ME200 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| ME200 · December 2019 (Supplementary) | 22 | 20 | 110.0% |
| ME200 · December 2020 (Supplementary) | 22 | 22 | 100.0% |
| ME200 · December 2022 (Supplementary) | 48 | 48 | 100.0% |
| ME200 · January 2022 (Supplementary) | 20 | 18 | 111.1% |
| ME200 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ME200 · Lune 2022 (Supplementary) | 20 | 20 | 100.0% |
| ME200 · May 2019 (Regular) | 18 | 18 | 100.0% |
| ME200 · May 2023 (Supplementary) | 48 | 44 | 109.1% |
| ME200 · May 2024 (Supplementary) | 36 | 30 | 120.0% |
| ME200 · September 2020 (Supplementary) | 14 | 12 | 116.7% |
| ME201 · April 2018 (Supplementary) | 13 | 13 | 100.0% |
| ME201 · December 2017 (Regular) | 12 | 12 | 100.0% |
| ME201 · December 2018 (Regular) | 9 | 9 | 100.0% |
| ME201 · December 2019 (Regular) | 15 | 15 | 100.0% |
| ME201 · December 2020 (Supplementary) | 10 | 11 | 90.9% |
| ME201 · December 2022 (Supplementary) | 9 | 8 | 112.5% |
| ME201 · December 2023 (Supplementary) | 5 | 5 | 100.0% |
| ME201 · Jannary 2022 (Supplementary) | 13 | 13 | 100.0% |
| ME201 · June 2024 (Supplementary) | 10 | 9 | 111.1% |
| ME201 · May 2019 (Supplementary) | 8 | 9 | 88.9% |
| ME201 · September 2020 (Supplementary) | 15 | 15 | 100.0% |
| ME202 · April 2018 (Regular) | 6 | 6 | 100.0% |
| ME202 · August 2021 (Supplementary) | 9 | 8 | 112.5% |
| ME202 · December 2018 (Supplementary) | 7 | 6 | 116.7% |
| ME202 · December 2019 (Supplementary) | 29 | 25 | 116.0% |
| ME202 · January 2024 (Supplementary) | 6 | 6 | 100.0% |
| ME202 · June 2022 (Supplementary) | 13 | 11 | 118.2% |
| ME202 · May 2019 (Regular) | 8 | 8 | 100.0% |
| ME202 · May 2023 (Supplementary) | 11 | 10 | 110.0% |
| ME202 · May 2024 (Supplementary) | 7 | 7 | 100.0% |
| ME202 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| ME203 · April 2018 (Supplementary) | 22 | 19 | 115.8% |
| ME203 · December 2017 (Regular) | 14 | 14 | 100.0% |
| ME203 · December 2018 (Regular) | 6 | 6 | 100.0% |
| ME203 · December 2019 (Regular) | 10 | 10 | 100.0% |
| ME203 · December 2020 (Supplementary) | 8 | 8 | 100.0% |
| ME203 · December 2022 (Supplementary) | 8 | 8 | 100.0% |
| ME203 · December 2023 (Supplementary) | 12 | 12 | 100.0% |
| ME203 · January 2022 (Supplementary) | 9 | 8 | 112.5% |
| ME203 · June 2024 (Supplementary) | 14 | 13 | 107.7% |
| ME203 · May 2019 (Supplementary) | 7 | 7 | 100.0% |
| ME203 · September 2020 (Supplementary) | 16 | 16 | 100.0% |
| ME204 · April 2018 (Regular) | 20 | 20 | 100.0% |
| ME204 · August 2021 (Supplementary) | 2 | 2 | 100.0% |
| ME204 · December 2018 (Supplementary) | 20 | 20 | 100.0% |
| ME204 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| ME204 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| ME204 · June 2022 (Supplementary) | 14 | 13 | 107.7% |
| ME204 · May 2023 (Supplementary) | 19 | 19 | 100.0% |
| ME204 · May 2024 (Supplementary) | 8 | 7 | 114.3% |
| ME204 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
| ME205 · April 2018 (Supplementary) | 23 | 23 | 100.0% |
| ME205 · December 2017 (Regular) | 26 | 26 | 100.0% |
| ME205 · December 2018 (Regular) | 17 | 17 | 100.0% |
| ME205 · December 2019 (Regular) | 20 | 20 | 100.0% |
| ME205 · December 2020 (Supplementary) | 20 | 20 | 100.0% |
| ME205 · December 2022 (Supplementary) | 6 | 6 | 100.0% |
| ME205 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| ME205 · May 2019 (Supplementary) | 11 | 11 | 100.0% |
| ME205 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| ME206 · April 2018 (Regular) | 15 | 15 | 100.0% |
| ME206 · August 2021 (Supplementary) | 16 | 16 | 100.0% |
| ME206 · December 2018 (Supplementary) | 22 | 22 | 100.0% |
| ME206 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| ME206 · January 2024 (Supplementary) | 31 | 21 | 147.6% |
| ME206 · June 2022 (Supplementary) | 9 | 9 | 100.0% |
| ME206 · May 2019 (Regular) | 8 | 8 | 100.0% |
| ME206 · May 2023 (Supplementary) | 15 | 15 | 100.0% |
| ME206 · May 2024 (Supplementary) | 22 | 22 | 100.0% |
| ME206 · September 2020 (Supplementary) | 11 | 10 | 110.0% |
| ME210 · April 2018 (Regular) | 58 | 58 | 100.0% |
| ME210 · August 2021 (Supplementary) | 18 | 16 | 112.5% |
| ME210 · December 2017 (Regular) | 4 | 4 | 100.0% |
| ME210 · December 2018 (Regular) | 22 | 22 | 100.0% |
| ME210 · December 2019 (Regular) | 28 | 28 | 100.0% |
| ME210 · December 2019 (Supplementary) | 8 | 8 | 100.0% |
| ME210 · December 2020 (Supplementary) | 14 | 14 | 100.0% |
| ME210 · December 2022 (Supplementary) | 40 | 40 | 100.0% |
| ME210 · December 2023 (Supplementary) | 10 | 10 | 100.0% |
| ME210 · January 2022 (Supplementary) | 10 | 10 | 100.0% |
| ME210 · January 2024 (Supplementary) | 4 | 4 | 100.0% |
| ME210 · Jvne 2022 (Supplementary) | 16 | 16 | 100.0% |
| ME210 · May 2019 (Regular) | 14 | 14 | 100.0% |
| ME210 · May 2019 (Supplementary) | 22 | 20 | 110.0% |
| ME210 · May 2023 (Supplementary) | 20 | 20 | 100.0% |
| ME210 · May 2024 (Supplementary) | 26 | 26 | 100.0% |
| ME210 · September 2020 (Supplementary) | 42 | 36 | 116.7% |
| ME211 · December 2020 (Supplementary) | 8 | 7 | 114.3% |
| ME220 · April 2018 (Regular) | 38 | 38 | 100.0% |
| ME220 · August 2021 (Supplementary) | 8 | 8 | 100.0% |
| ME220 · December 2018 (Supplementary) | 18 | 16 | 112.5% |
| ME220 · December 2019 (Regular) | 4 | 4 | 100.0% |
| ME220 · December 2019 (Supplementary) | 4 | 4 | 100.0% |
| ME220 · December 2020 (Regular) | 36 | 36 | 100.0% |
| ME220 · December 2023 (Supplementary) | 52 | 50 | 104.0% |
| ME220 · January 2022 (Supplementary) | 2 | 2 | 100.0% |
| ME220 · January 2023 (Supplementary) | 42 | 40 | 105.0% |
| ME220 · June 2022 (Supplementary) | 54 | 52 | 103.8% |
| ME220 · May 2019 (Regular) | 12 | 12 | 100.0% |
| ME220 · May 2023 (Supplementary) | 34 | 34 | 100.0% |
| ME220 · September 2020 (Supplementary) | 24 | 24 | 100.0% |
| ME301 · April 2018 (Supplementary) | 24 | 24 | 100.0% |
| ME301 · December 2017 (Regular) | 20 | 20 | 100.0% |
| ME301 · December 2018 (Regular) | 10 | 10 | 100.0% |
| ME301 · December 2019 (Regular) | 20 | 20 | 100.0% |
| ME301 · December 2020 (Regular) | 12 | 12 | 100.0% |
| ME301 · December 2023 (Supplementary) | 16 | 16 | 100.0% |
| ME301 · January 2022 (Supplementary) | 20 | 18 | 111.1% |
| ME301 · January 2023 (Supplementary) | 30 | 30 | 100.0% |
| ME301 · June 2024 (Supplementary) | 14 | 14 | 100.0% |
| ME301 · May 2019 (Regular) | 44 | 44 | 100.0% |
| ME301 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| ME302 · April 2018 (Regular) | 7 | 7 | 100.0% |
| ME302 · December 2019 (Supplementary) | 9 | 9 | 100.0% |
| ME302 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| ME302 · July 2021 (Regular) | 19 | 19 | 100.0% |
| ME302 · May 2019 (Regular) | 8 | 8 | 100.0% |
| ME302 · May 2023 (Supplementary) | 12 | 12 | 100.0% |
| ME302 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| ME302 · September 2020 (Supplementary) | 7 | 7 | 100.0% |
| ME303 · April 2018 (Supplementary) | 15 | 15 | 100.0% |
| ME303 · December 2017 (Regular) | 18 | 18 | 100.0% |
| ME303 · December 2018 (Regular) | 25 | 25 | 100.0% |
| ME303 · December 2019 (Regular) | 6 | 6 | 100.0% |
| ME303 · December 2020 (Regular) | 8 | 8 | 100.0% |
| ME303 · December 2023 (Supplementary) | 17 | 17 | 100.0% |
| ME303 · January 2023 (Supplementary) | 5 | 5 | 100.0% |
| ME303 · June 2024 (Supplementary) | 12 | 12 | 100.0% |
| ME303 · May 2019 (Supplementary) | 15 | 15 | 100.0% |
| ME303 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| ME304 · April 2018 (Regular) | 13 | 13 | 100.0% |
| ME304 · December 2019 (Supplementary) | 10 | 8 | 125.0% |
| ME304 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| ME304 · July 2021 (Regular) | 28 | 28 | 100.0% |
| ME304 · May 2019 (Regular) | 10 | 10 | 100.0% |
| ME304 · May 2022 (Supplementary) | 9 | 9 | 100.0% |
| ME304 · May 2023 (Supplementary) | 8 | 8 | 100.0% |
| ME304 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| ME304 · September 2020 (Supplementary) | 23 | 20 | 115.0% |
| ME305 · April 2018 (Supplementary) | 10 | 10 | 100.0% |
| ME305 · December 2017 (Regular) | 13 | 13 | 100.0% |
| ME305 · December 2018 (Regular) | 11 | 11 | 100.0% |
| ME305 · December 2019 (Regular) | 4 | 4 | 100.0% |
| ME305 · December 2020 (Regular) | 12 | 12 | 100.0% |
| ME305 · December 2023 (Supplementary) | 3 | 3 | 100.0% |
| ME305 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| ME305 · January 2023 (Supplementary) | 6 | 6 | 100.0% |
| ME305 · May 2019 (Supplementary) | 11 | 10 | 110.0% |
| ME305 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| ME306 · April 2018 (Regular) | 11 | 11 | 100.0% |
| ME306 · December 2019 (Supplementary) | 6 | 6 | 100.0% |
| ME306 · July 2021 (Regular) | 9 | 9 | 100.0% |
| ME306 · May 2019 (Regular) | 5 | 5 | 100.0% |
| ME306 · May 2022 (Supplementary) | 13 | 13 | 100.0% |
| ME306 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| ME306 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| ME308 · April 2018 (Regular) | 18 | 18 | 100.0% |
| ME308 · December 2019 (Supplementary) | 21 | 20 | 105.0% |
| ME308 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| ME308 · July 2021 (Regular) | 28 | 28 | 100.0% |
| ME308 · May 2019 (Regular) | 27 | 27 | 100.0% |
| ME308 · May 2022 (Supplementary) | 21 | 19 | 110.5% |
| ME308 · May 2023 (Supplementary) | 10 | 9 | 111.1% |
| ME308 · September 2020 (Supplementary) | 15 | 15 | 100.0% |
| ME312 · April 2018 (Regular) | 6 | 6 | 100.0% |
| ME312 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| ME312 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| ME312 · July 2021 (Regular) | 25 | 25 | 100.0% |
| ME312 · May 2019 (Regular) | 28 | 28 | 100.0% |
| ME312 · May 2022 (Supplementary) | 17 | 16 | 106.2% |
| ME312 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| ME312 · September 2020 (Supplementary) | 25 | 25 | 100.0% |
| ME352 · July 2021 (Regular) | 40 | 48 | 83.3% |
| ME352 · May 2019 (Regular) | 0 | 72 | 0.0% |
| ME366 · April 2018 (Regular) | 14 | 14 | 100.0% |
| ME366 · December 2019 (Supplementary) | 24 | 24 | 100.0% |
| ME366 · July 2021 (Regular) | 17 | 17 | 100.0% |
| ME366 · May 2019 (Regular) | 11 | 11 | 100.0% |
| ME366 · May 2022 (Supplementary) | 4 | 4 | 100.0% |
| ME366 · May 2023 (Supplementary) | 2 | 2 | 100.0% |
| ME367 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| ME367 · December 2017 (Regular) | 2 | 2 | 100.0% |
| ME367 · December 2018 (Regular) | 2 | 2 | 100.0% |
| ME367 · December 2019 (Regular) | 16 | 15 | 106.7% |
| ME367 · December 2020 (Regular) | 16 | 16 | 100.0% |
| ME367 · January 2022 (Supplementary) | 26 | 25 | 104.0% |
| ME367 · January 2023 (Supplementary) | 4 | 4 | 100.0% |
| ME367 · May 2019 (Supplementary) | 11 | 10 | 110.0% |
| ME367 · September 2020 (Supplementary) | 15 | 15 | 100.0% |
| ME368 · April 2018 (Regular) | 6 | 6 | 100.0% |
| ME368 · July 2021 (Regular) | 12 | 12 | 100.0% |
| ME368 · June 2020 (Regular) | 4 | 4 | 100.0% |
| ME368 · May 2019 (Regular) | 9 | 9 | 100.0% |
| ME369 · December 2017 (Regular) | 1 | 1 | 100.0% |
| ME369 · December 2018 (Regular) | 6 | 6 | 100.0% |
| ME369 · December 2019 (Regular) | 2 | 2 | 100.0% |
| ME369 · December 2020 (Regular) | 1 | 1 | 100.0% |
| ME369 · January 2022 (Supplementary) | 31 | 28 | 110.7% |
| ME369 · May 2019 (Supplementary) | 3 | 3 | 100.0% |
| ME369 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| ME372 · April 2018 (Regular) | 0 | 16 | 0.0% |
| ME372 · May 2019 (Regular) | 0 | 13 | 0.0% |
| ME376 · April 2018 (Regular) | 4 | 4 | 100.0% |
| ME376 · December 2019 (Supplementary) | 17 | 17 | 100.0% |
| ME376 · July 2021 (Regular) | 16 | 16 | 100.0% |
| ME376 · May 2019 (Regular) | 15 | 15 | 100.0% |
| ME376 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| ME401 · August 2021 (Supplementary) | 14 | 13 | 107.7% |
| ME401 · December 2018 (Regular) | 18 | 18 | 100.0% |
| ME401 · December 2019 (Regular) | 13 | 13 | 100.0% |
| ME401 · December 2020 (Regular) | 8 | 8 | 100.0% |
| ME401 · December 2021 (Regular) | 18 | 18 | 100.0% |
| ME401 · December 2023 (Supplementary) | 11 | 11 | 100.0% |
| ME401 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| ME401 · June 2022 (Supplementary) | 13 | 11 | 118.2% |
| ME401 · May 2024 (Supplementary) | 10 | 10 | 100.0% |
| ME401 · Sept 2020 (Supplementary) | 19 | 17 | 111.8% |
| ME402 · August 2021 (Supplementary) | 11 | 10 | 110.0% |
| ME402 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| ME402 · June 2022 (Regular) | 4 | 4 | 100.0% |
| ME402 · June 2023 (Supplementary) | 11 | 10 | 110.0% |
| ME402 · May 2019 (Regular) | 7 | 7 | 100.0% |
| ME402 · May 2024 (Supplementary) | 13 | 12 | 108.3% |
| ME402 · October 2019 (Supplementary) | 4 | 4 | 100.0% |
| ME402 · October 2022 (Supplementary) | 12 | 12 | 100.0% |
| ME402 · September 2020 (Supplementary) | 8 | 7 | 114.3% |
| ME403 · December 2018 (Regular) | 5 | 5 | 100.0% |
| ME403 · December 2019 (Regular) | 3 | 3 | 100.0% |
| ME403 · December 2020 (Regular) | 14 | 14 | 100.0% |
| ME403 · December 2021 (Regular) | 18 | 18 | 100.0% |
| ME403 · January 2023 (Supplementary) | 4 | 4 | 100.0% |
| ME403 · Jvne 2022 (Supplementary) | 6 | 6 | 100.0% |
| ME403 · May 2019 (Supplementary) | 2 | 2 | 100.0% |
| ME403 · September 2020 (Supplementary) | 7 | 7 | 100.0% |
| ME404 · August 2021 (Supplementary) | 36 | 36 | 100.0% |
| ME404 · January 2024 (Supplementary) | 17 | 16 | 106.2% |
| ME404 · June 2022 (Regular) | 7 | 7 | 100.0% |
| ME404 · June 2023 (Supplementary) | 7 | 7 | 100.0% |
| ME404 · May 2019 (Regular) | 17 | 17 | 100.0% |
| ME404 · October 2019 (Supplementary) | 5 | 3 | 166.7% |
| ME404 · October 2022 (Supplementary) | 6 | 6 | 100.0% |
| ME404 · September 2020 (Supplementary) | 31 | 31 | 100.0% |
| ME405 · August 2021 (Supplementary) | 14 | 12 | 116.7% |
| ME405 · December 2018 (Regular) | 20 | 20 | 100.0% |
| ME405 · December 2019 (Regular) | 29 | 29 | 100.0% |
| ME405 · December 2020 (Regular) | 22 | 22 | 100.0% |
| ME405 · December 2021 (Regular) | 16 | 16 | 100.0% |
| ME405 · December 2023 (Supplementary) | 35 | 34 | 102.9% |
| ME405 · January 2023 (Supplementary) | 19 | 18 | 105.6% |
| ME405 · June 2022 (Supplementary) | 14 | 13 | 107.7% |
| ME405 · June 2024 (Supplementary) | 27 | 26 | 103.8% |
| ME405 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| ME405 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| ME407 · August 2021 (Supplementary) | 18 | 18 | 100.0% |
| ME407 · December 2018 (Regular) | 13 | 13 | 100.0% |
| ME407 · December 2019 (Regular) | 14 | 14 | 100.0% |
| ME407 · December 2020 (Regular) | 7 | 7 | 100.0% |
| ME407 · December 2021 (Regular) | 6 | 6 | 100.0% |
| ME407 · December 2023 (Supplementary) | 1 | 1 | 100.0% |
| ME407 · January 2023 (Supplementary) | 5 | 5 | 100.0% |
| ME407 · June 2022 (Supplementary) | 1 | 1 | 100.0% |
| ME407 · May 2019 (Supplementary) | 2 | 2 | 100.0% |
| ME407 · May 2024 (Supplementary) | 5 | 5 | 100.0% |
| ME409 · December 2018 (Regular) | 15 | 15 | 100.0% |
| ME409 · December 2019 (Regular) | 7 | 7 | 100.0% |
| ME409 · December 2020 (Regular) | 14 | 14 | 100.0% |
| ME409 · December 2021 (Regular) | 20 | 20 | 100.0% |
| ME409 · December 2023 (Supplementary) | 16 | 15 | 106.7% |
| ME409 · January 2023 (Supplementary) | 14 | 14 | 100.0% |
| ME409 · June 2022 (Supplementary) | 25 | 24 | 104.2% |
| ME409 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| ME409 · May 2024 (Supplementary) | 10 | 10 | 100.0% |
| ME409 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| ME462 · May 2019 (Regular) | 9 | 9 | 100.0% |
| ME463 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| ME463 · December 2018 (Regular) | 7 | 7 | 100.0% |
| ME463 · December 2019 (Regular) | 3 | 3 | 100.0% |
| ME463 · December 2020 (Regular) | 12 | 12 | 100.0% |
| ME463 · December 2021 (Regular) | 27 | 27 | 100.0% |
| ME463 · December 2023 (Supplementary) | 11 | 11 | 100.0% |
| ME463 · January 2023 (Supplementary) | 21 | 21 | 100.0% |
| ME463 · June 2022 (Supplementary) | 17 | 17 | 100.0% |
| ME463 · May 2019 (Supplementary) | 18 | 17 | 105.9% |
| ME463 · September 2020 (Supplementary) | 2 | 2 | 100.0% |
| ME467 · December 2018 (Regular) | 1 | 1 | 100.0% |
| ME467 · May 2019 (Supplementary) | 8 | 8 | 100.0% |
| ME476 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| ME476 · June 2022 (Regular) | 12 | 12 | 100.0% |
| ME476 · June 2023 (Supplementary) | 29 | 26 | 111.5% |
| ME476 · May 2019 (Regular) | 7 | 7 | 100.0% |
| ME476 · October 2022 (Supplementary) | 18 | 16 | 112.5% |
| ME476 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| MET201 · December 2020 (Regular) | 13 | 13 | 100.0% |
| MET201 · December 2021 (Regular) | 17 | 17 | 100.0% |
| MET201 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MET201 · December 2023 (Regular) | 32 | 32 | 100.0% |
| MET201 · December 2023 (Supplementary) | 21 | 18 | 116.7% |
| MET201 · December 2025 (Supplementary) | 23 | 23 | 100.0% |
| MET201 · June 2026 (Supplementary) | 19 | 17 | 111.8% |
| MET201 · May 2025 (Regular) | 13 | 13 | 100.0% |
| MET201 · November 2024 (Regular) | 17 | 16 | 106.2% |
| MET202 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MET202 · January 2024 (Supplementary) | 23 | 20 | 115.0% |
| MET202 · January 2026 (Supplementary) | 20 | 20 | 100.0% |
| MET202 · July 2021 (Regular) | 22 | 22 | 100.0% |
| MET202 · June 2022 (Regular) | 16 | 16 | 100.0% |
| MET202 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET202 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| MET202 · May 2024 (Regular) | 16 | 16 | 100.0% |
| MET202 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| MET203 · December 2020 (Regular) | 5 | 5 | 100.0% |
| MET203 · December 2021 (Regular) | 18 | 18 | 100.0% |
| MET203 · December 2022 (Regular) | 10 | 10 | 100.0% |
| MET203 · December 2023 (Regular) | 17 | 17 | 100.0% |
| MET203 · December 2025 (Supplementary) | 17 | 17 | 100.0% |
| MET203 · June 2026 (Supplementary) | 15 | 15 | 100.0% |
| MET203 · May 2025 (Regular) | 19 | 19 | 100.0% |
| MET203 · November 2024 (Regular) | 19 | 19 | 100.0% |
| MET204 · April 2025 (Regular) | 29 | 29 | 100.0% |
| MET204 · December 2025 (Supplementary) | 22 | 22 | 100.0% |
| MET204 · January 2024 (Supplementary) | 17 | 13 | 130.8% |
| MET204 · July 2021 (Regular) | 20 | 20 | 100.0% |
| MET204 · June 2022 (Regular) | 14 | 14 | 100.0% |
| MET204 · June 2023 (Regular) | 11 | 11 | 100.0% |
| MET204 · June 2023 (Supplementary) | 24 | 22 | 109.1% |
| MET204 · May 2024 (Regular) | 10 | 10 | 100.0% |
| MET204 · May 2026 (Supplementary) | 29 | 28 | 103.6% |
| MET205 · December 2020 (Regular) | 14 | 14 | 100.0% |
| MET205 · December 2021 (Regular) | 18 | 18 | 100.0% |
| MET205 · December 2022 (Regular) | 20 | 20 | 100.0% |
| MET205 · December 2023 (Regular) | 25 | 25 | 100.0% |
| MET205 · December 2023 (Supplementary) | 31 | 29 | 106.9% |
| MET205 · December 2025 (Supplementary) | 27 | 27 | 100.0% |
| MET205 · June 2026 (Supplementary) | 18 | 17 | 105.9% |
| MET205 · May 2025 (Regular) | 13 | 12 | 108.3% |
| MET205 · November 2024 (Regular) | 14 | 14 | 100.0% |
| MET206 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MET206 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| MET206 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| MET206 · July 2021 (Regular) | 21 | 21 | 100.0% |
| MET206 · June 2022 (Regular) | 21 | 21 | 100.0% |
| MET206 · June 2023 (Regular) | 12 | 12 | 100.0% |
| MET206 · June 2023 (Supplementary) | 26 | 26 | 100.0% |
| MET206 · May 2024 (Regular) | 11 | 11 | 100.0% |
| MET206 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| MET285 · December 2020 (Regular) | 6 | 7 | 85.7% |
| MET296 · July 2021 (Regular) | 6 | 8 | 75.0% |
| MET296 · June 2022 (Regular) | 7 | 7 | 100.0% |
| MET296 · June 2023 (Regular) | 8 | 8 | 100.0% |
| MET296 · May 2025 (Regular) | 24 | 24 | 100.0% |
| MET301 · December 2021 (Regular) | 16 | 15 | 106.7% |
| MET301 · December 2022 (Regular) | 11 | 10 | 110.0% |
| MET301 · December 2023 (Regular) | 14 | 14 | 100.0% |
| MET301 · June 2024 (Supplementary) | 30 | 29 | 103.4% |
| MET301 · June 2026 (Supplementary) | 25 | 24 | 104.2% |
| MET301 · May 2025 (Supplementary) | 21 | 21 | 100.0% |
| MET301 · November 2024 (Regular) | 11 | 11 | 100.0% |
| MET301 · November 2025 (Regular) | 28 | 28 | 100.0% |
| MET302 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| MET302 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| MET302 · June 2022 (Regular) | 18 | 18 | 100.0% |
| MET302 · June 2023 (Regular) | 18 | 18 | 100.0% |
| MET302 · May 2023 (Supplementary) | 15 | 15 | 100.0% |
| MET302 · May 2024 (Regular) | 19 | 19 | 100.0% |
| MET303 · December 2021 (Regular) | 28 | 28 | 100.0% |
| MET303 · December 2022 (Regular) | 20 | 20 | 100.0% |
| MET303 · December 2023 (Regular) | 23 | 23 | 100.0% |
| MET303 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| MET303 · June 2026 (Supplementary) | 24 | 24 | 100.0% |
| MET303 · May 2025 (Supplementary) | 28 | 29 | 96.6% |
| MET303 · November 2024 (Regular) | 23 | 23 | 100.0% |
| MET303 · November 2025 (Regular) | 21 | 21 | 100.0% |
| MET304 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| MET304 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| MET304 · June 2022 (Regular) | 30 | 30 | 100.0% |
| MET304 · June 2023 (Regular) | 13 | 13 | 100.0% |
| MET304 · May 2023 (Supplementary) | 19 | 19 | 100.0% |
| MET304 · May 2024 (Regular) | 13 | 13 | 100.0% |
| MET305 · December 2021 (Regular) | 16 | 16 | 100.0% |
| MET305 · December 2022 (Regular) | 24 | 24 | 100.0% |
| MET305 · December 2023 (Regular) | 24 | 24 | 100.0% |
| MET305 · June 2026 (Supplementary) | 24 | 22 | 109.1% |
| MET305 · May 2025 (Regular) | 26 | 26 | 100.0% |
| MET305 · November 2024 (Regular) | 10 | 10 | 100.0% |
| MET305 · November 2025 (Regular) | 28 | 28 | 100.0% |
| MET306 · April 2025 (Regular) | 27 | 27 | 100.0% |
| MET306 · December 2025 (Supplementary) | 20 | 19 | 105.3% |
| MET306 · January 2024 (Supplementary) | 10 | 9 | 111.1% |
| MET306 · June 2022 (Regular) | 8 | 8 | 100.0% |
| MET306 · June 2023 (Regular) | 23 | 23 | 100.0% |
| MET306 · May 2023 (Supplementary) | 20 | 20 | 100.0% |
| MET306 · May 2024 (Regular) | 24 | 24 | 100.0% |
| MET307 · December 2021 (Regular) | 23 | 23 | 100.0% |
| MET307 · December 2022 (Regular) | 18 | 18 | 100.0% |
| MET307 · December 2023 (Regular) | 22 | 22 | 100.0% |
| MET307 · June 2026 (Supplementary) | 21 | 17 | 123.5% |
| MET307 · May 2025 (Supplementary) | 29 | 29 | 100.0% |
| MET307 · November 2024 (Regular) | 7 | 7 | 100.0% |
| MET307 · November 2025 (Regular) | 29 | 29 | 100.0% |
| MET312 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MET312 · December 2025 (Supplementary) | 22 | 21 | 104.8% |
| MET312 · January 2024 (Supplementary) | 12 | 10 | 120.0% |
| MET312 · June 2022 (Regular) | 23 | 23 | 100.0% |
| MET312 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET312 · May 2023 (Supplementary) | 26 | 26 | 100.0% |
| MET352 · January 2024 (Supplementary) | 23 | 23 | 100.0% |
| MET352 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET352 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET372 · April 2025 (Regular) | 28 | 27 | 103.7% |
| MET372 · December 2025 (Supplementary) | 24 | 22 | 109.1% |
| MET372 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| MET372 · June 2022 (Regular) | 24 | 24 | 100.0% |
| MET372 · June 2023 (Regular) | 23 | 23 | 100.0% |
| MET372 · May 2023 (Supplementary) | 24 | 24 | 100.0% |
| MET372 · May 2024 (Supplementary) | 20 | 19 | 105.3% |
| MET397 · December 2021 (Regular) | 9 | 9 | 100.0% |
| MET397 · December 2023 (Regular) | 13 | 14 | 92.9% |
| MET397 · December 2024 (Regular) | 8 | 8 | 100.0% |
| MET398 · June 2022 (Regular) | 19 | 20 | 95.0% |
| MET401 · April 2025 (Supplementary) | 10 | 11 | 90.9% |
| MET401 · December 2022 (Regular) | 12 | 12 | 100.0% |
| MET401 · December 2023 (Regular) | 13 | 13 | 100.0% |
| MET401 · May 2023 (Supplementary) | 12 | 12 | 100.0% |
| MET401 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| MET401 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| MET401 · November 2024 (Regular) | 10 | 10 | 100.0% |
| MET402 · August 2024 (Supplementary) | 13 | 12 | 108.3% |
| MET402 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET402 · May 2024 (Regular) | 13 | 13 | 100.0% |
| MET402 · October 2023 (Supplementary) | 14 | 14 | 100.0% |
| MET402 · September 2025 (Supplementary) | 30 | 28 | 107.1% |
| MET402 · September 2026 (Supplementary) | 21 | 21 | 100.0% |
| MET413 · December 2022 (Regular) | 23 | 23 | 100.0% |
| MET413 · December 2023 (Regular) | 24 | 24 | 100.0% |
| MET413 · May 2023 (Supplementary) | 27 | 25 | 108.0% |
| MET413 · May 2024 (Supplementary) | 25 | 25 | 100.0% |
| MET413 · May 2026 (Supplementary) | 24 | 23 | 104.3% |
| MET413 · November 2024 (Regular) | 22 | 22 | 100.0% |
| MET414 · August 2024 (Supplementary) | 21 | 21 | 100.0% |
| MET414 · Jwte 2023 (Regular) | 22 | 22 | 100.0% |
| MET414 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET414 · September 2026 (Supplementary) | 19 | 19 | 100.0% |
| MET416 · June 2023 (Regular) | 2 | 2 | 100.0% |
| MET416 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET416 · September 2026 (Supplementary) | 19 | 19 | 100.0% |
| MET445 · April 2025 (Supplementary) | 25 | 24 | 104.2% |
| MET445 · December 2022 (Regular) | 27 | 27 | 100.0% |
| MET445 · May 2023 (Supplementary) | 26 | 25 | 104.0% |
| MET445 · May 2024 (Supplementary) | 30 | 28 | 107.1% |
| MET445 · May 2026 (Supplementary) | 23 | 23 | 100.0% |
| MET445 · November 2024 (Regular) | 27 | 27 | 100.0% |
| MET458 · June 2023 (Regular) | 22 | 26 | 84.6% |
| MET458 · May 2024 (Regular) | 18 | 18 | 100.0% |
| MET463 · April 2025 (Supplementary) | 23 | 19 | 121.1% |
| MET463 · December 2022 (Regular) | 15 | 15 | 100.0% |
| MET463 · December 2023 (Regular) | 12 | 12 | 100.0% |
| MET463 · May 2023 (Supplementary) | 19 | 15 | 126.7% |
| MET463 · May 2024 (Supplementary) | 15 | 13 | 115.4% |
| MET463 · May 2026 (Supplementary) | 27 | 26 | 103.8% |
| MET463 · November 2024 (Regular) | 23 | 23 | 100.0% |
| MET463 · November 2025 (Regular) | 23 | 23 | 100.0% |
| MET464 · June 2023 (Regular) | 8 | 8 | 100.0% |
| MET464 · May 2024 (Regular) | 18 | 18 | 100.0% |
| MET464 · September 2026 (Supplementary) | 22 | 22 | 100.0% |
| MET466 · June 2023 (Regular) | 18 | 18 | 100.0% |
| MET466 · May 2024 (Regular) | 29 | 29 | 100.0% |
| MET466 · October 2023 (Supplementary) | 22 | 21 | 104.8% |
| MET468 · August 2024 (Supplementary) | 6 | 5 | 120.0% |
| MET468 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET468 · September 2026 (Supplementary) | 21 | 20 | 105.0% |
| MET478 · June 2023 (Regular) | 24 | 23 | 104.3% |
| MET478 · October 2023 (Supplementary) | 22 | 22 | 100.0% |
| MP469 · January 2024 (Supplementary) | 42 | 42 | 100.0% |
| MP469 · June 2022 (Regular) | 102 | 102 | 100.0% |
| MP469 · June 2023 (Supplementary) | 78 | 78 | 100.0% |
| MP469 · May 2019 (Regular) | 54 | 54 | 100.0% |
| MP469 · May 2024 (Supplementary) | 54 | 54 | 100.0% |
| MP469 · October 2019 (Supplementary) | 18 | 18 | 100.0% |
| MP469 · October 2022 (Supplementary) | 12 | 12 | 100.0% |
| MP469 · September 2020 (Supplementary) | 24 | 24 | 100.0% |
| MR201 · December 2018 (Regular) | 7 | 7 | 100.0% |
| MR201 · December 2020 (Supplementary) | 17 | 15 | 113.3% |
| MR201 · December 2022 (Supplementary) | 12 | 11 | 109.1% |
| MR201 · January 2022 (Supplementary) | 11 | 10 | 110.0% |
| MR201 · May 2019 (Supplementary) | 24 | 20 | 120.0% |
| MR201 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| MR202 · August 2021 (Supplementary) | 2 | 2 | 100.0% |
| MR202 · December 2019 (Supplementary) | 15 | 14 | 107.1% |
| MR202 · January 2024 (Supplementary) | 16 | 13 | 123.1% |
| MR202 · June 2022 (Supplementary) | 14 | 13 | 107.7% |
| MR202 · May 2019 (Regular) | 7 | 7 | 100.0% |
| MR202 · May 2023 (Supplementary) | 14 | 13 | 107.7% |
| MR202 · May 2024 (Supplementary) | 8 | 7 | 114.3% |
| MR202 · September 2020 (Supplementary) | 13 | 12 | 108.3% |
| MR205 · December 2018 (Regular) | 8 | 8 | 100.0% |
| MR205 · December 2019 (Regular) | 15 | 15 | 100.0% |
| MR205 · December 2020 (Supplementary) | 12 | 11 | 109.1% |
| MR205 · December 2022 (Supplementary) | 14 | 13 | 107.7% |
| MR205 · December 2023 (Supplementary) | 12 | 11 | 109.1% |
| MR205 · January 2022 (Supplementary) | 14 | 12 | 116.7% |
| MR205 · June 2024 (Supplementary) | 26 | 25 | 104.0% |
| MR205 · May 2019 (Supplementary) | 8 | 7 | 114.3% |
| MR205 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| MR301 · December 2020 (Regular) | 10 | 10 | 100.0% |
| MR301 · December 2023 (Supplementary) | 9 | 9 | 100.0% |
| MR301 · January 2022 (Supplementary) | 15 | 13 | 115.4% |
| MR301 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| MR301 · June 2024 (Supplementary) | 5 | 3 | 166.7% |
| MR301 · September 2020 (Supplementary) | 15 | 13 | 115.4% |
| MR302 · July 2021 (Regular) | 17 | 17 | 100.0% |
| MR303 · December 2019 (Regular) | 8 | 8 | 100.0% |
| MR303 · December 2020 (Regular) | 12 | 12 | 100.0% |
| MR303 · December 2023 (Supplementary) | 8 | 8 | 100.0% |
| MR303 · January 2023 (Supplementary) | 14 | 13 | 107.7% |
| MR303 · June 2024 (Supplementary) | 16 | 14 | 114.3% |
| MR303 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| MR304 · January 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR304 · July 2021 (Regular) | 13 | 13 | 100.0% |
| MR304 · May 2022 (Supplementary) | 10 | 10 | 100.0% |
| MR304 · May 2023 (Supplementary) | 9 | 5 | 180.0% |
| MR304 · May 2024 (Supplementary) | 10 | 8 | 125.0% |
| MR305 · December 2019 (Regular) | 19 | 19 | 100.0% |
| MR305 · December 2020 (Regular) | 7 | 7 | 100.0% |
| MR305 · January 2022 (Supplementary) | 20 | 19 | 105.3% |
| MR305 · January 2023 (Supplementary) | 15 | 11 | 136.4% |
| MR305 · June 2024 (Supplementary) | 8 | 1 | 800.0% |
| MR305 · September 2020 (Supplementary) | 11 | 11 | 100.0% |
| MR306 · July 2021 (Regular) | 6 | 6 | 100.0% |
| MR306 · May 2022 (Supplementary) | 18 | 18 | 100.0% |
| MR306 · May 2023 (Supplementary) | 17 | 17 | 100.0% |
| MR307 · December 2019 (Regular) | 6 | 6 | 100.0% |
| MR307 · December 2020 (Regular) | 9 | 9 | 100.0% |
| MR307 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| MR307 · January 2022 (Supplementary) | 21 | 16 | 131.2% |
| MR307 · January 2023 (Supplementary) | 18 | 17 | 105.9% |
| MR307 · September 2020 (Supplementary) | 19 | 12 | 158.3% |
| MR308 · July 2021 (Regular) | 11 | 11 | 100.0% |
| MR308 · May 2022 (Supplementary) | 7 | 5 | 140.0% |
| MR352 · July 2021 (Regular) | 14 | 14 | 100.0% |
| MR362 · July 2021 (Regular) | 8 | 8 | 100.0% |
| MR363 · December 2019 (Regular) | 19 | 19 | 100.0% |
| MR363 · December 2020 (Regular) | 11 | 11 | 100.0% |
| MR363 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| MR363 · January 2022 (Supplementary) | 15 | 13 | 115.4% |
| MR363 · January 2023 (Supplementary) | 11 | 9 | 122.2% |
| MR363 · June 2024 (Supplementary) | 19 | 17 | 111.8% |
| MR363 · September 2020 (Supplementary) | 16 | 15 | 106.7% |
| MR364 · July 2021 (Regular) | 8 | 8 | 100.0% |
| MR364 · June 2020 (Regular) | 12 | 12 | 100.0% |
| MR401 · December 2020 (Regular) | 9 | 9 | 100.0% |
| MR401 · December 2021 (Regular) | 14 | 14 | 100.0% |
| MR401 · January 2023 (Supplementary) | 20 | 19 | 105.3% |
| MR401 · June 2022 (Supplementary) | 16 | 16 | 100.0% |
| MR401 · May 2024 (Supplementary) | 12 | 10 | 120.0% |
| MR402 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| MR402 · June 2022 (Regular) | 11 | 11 | 100.0% |
| MR402 · June 2023 (Supplementary) | 11 | 10 | 110.0% |
| MR402 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| MR402 · October 2022 (Supplementary) | 14 | 13 | 107.7% |
| MR403 · August 2021 (Supplementary) | 14 | 13 | 107.7% |
| MR403 · December 2020 (Regular) | 18 | 18 | 100.0% |
| MR403 · December 2021 (Regular) | 6 | 6 | 100.0% |
| MR403 · January 2023 (Supplementary) | 17 | 15 | 113.3% |
| MR403 · June 2022 (Supplementary) | 18 | 17 | 105.9% |
| MR403 · May 2024 (Supplementary) | 23 | 22 | 104.5% |
| MR404 · August 2021 (Supplementary) | 13 | 12 | 108.3% |
| MR404 · June 2022 (Regular) | 10 | 10 | 100.0% |
| MR404 · June 2023 (Supplementary) | 11 | 9 | 122.2% |
| MR404 · May 2024 (Supplementary) | 18 | 16 | 112.5% |
| MR405 · December 2020 (Regular) | 10 | 10 | 100.0% |
| MR405 · December 2021 (Regular) | 19 | 18 | 105.6% |
| MR405 · January 2023 (Supplementary) | 10 | 10 | 100.0% |
| MR405 · Jwre 2022 (Supplementary) | 8 | 7 | 114.3% |
| MR405 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| MR407 · December 2020 (Regular) | 7 | 7 | 100.0% |
| MR407 · December 2021 (Regular) | 6 | 6 | 100.0% |
| MR407 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| MR407 · May 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR409 · December 2020 (Regular) | 13 | 13 | 100.0% |
| MR409 · December 2021 (Regular) | 12 | 11 | 109.1% |
| MR409 · June 2022 (Supplementary) | 8 | 7 | 114.3% |
| MR409 · May 2024 (Supplementary) | 13 | 8 | 162.5% |
| MR463 · December 2021 (Regular) | 10 | 10 | 100.0% |
| MR465 · August 2021 (Supplementary) | 8 | 7 | 114.3% |
| MR465 · December 2021 (Regular) | 12 | 12 | 100.0% |
| MR465 · December 2023 (Supplementary) | 8 | 8 | 100.0% |
| MR465 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| MR465 · June 2022 (Supplementary) | 15 | 14 | 107.1% |
| MR465 · May 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR468 · August 2021 (Supplementary) | 9 | 8 | 112.5% |
| MR468 · June 2022 (Regular) | 11 | 11 | 100.0% |
| MR468 · June 2023 (Supplementary) | 8 | 7 | 114.3% |
| MR468 · May 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR469 · January 2023 (Supplementary) | 14 | 14 | 100.0% |
| MRT201 · December 2020 (Regular) | 21 | 21 | 100.0% |
| MRT201 · December 2021 (Regular) | 15 | 15 | 100.0% |
| MRT201 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MRT201 · December 2023 (Regular) | 10 | 10 | 100.0% |
| MRT201 · December 2025 (Supplementary) | 18 | 18 | 100.0% |
| MRT201 · June 2024 (Supplementary) | 20 | 20 | 100.0% |
| MRT201 · June 2026 (Supplementary) | 22 | 21 | 104.8% |
| MRT201 · May 2025 (Regular) | 20 | 20 | 100.0% |
| MRT201 · November 2024 (Regular) | 17 | 17 | 100.0% |
| MRT202 · April 2025 (Regular) | 20 | 20 | 100.0% |
| MRT202 · January 2024 (Supplementary) | 16 | 11 | 145.5% |
| MRT202 · January 2026 (Supplementary) | 21 | 21 | 100.0% |
| MRT202 · July 2021 (Regular) | 21 | 21 | 100.0% |
| MRT202 · June 2022 (Regular) | 17 | 16 | 106.2% |
| MRT202 · June 2023 (Regular) | 23 | 23 | 100.0% |
| MRT202 · June 2023 (Supplementary) | 17 | 17 | 100.0% |
| MRT202 · May 2024 (Regular) | 10 | 10 | 100.0% |
| MRT202 · May 2026 (Supplementary) | 30 | 30 | 100.0% |
| MRT203 · December 2020 (Regular) | 24 | 24 | 100.0% |
| MRT203 · December 2021 (Regular) | 15 | 15 | 100.0% |
| MRT203 · December 2022 (Regular) | 11 | 11 | 100.0% |
| MRT203 · December 2023 (Regular) | 18 | 18 | 100.0% |
| MRT203 · December 2025 (Supplementary) | 26 | 21 | 123.8% |
| MRT203 · June 2026 (Supplementary) | 19 | 18 | 105.6% |
| MRT203 · May 2025 (Regular) | 12 | 12 | 100.0% |
| MRT203 · November 2024 (Regular) | 17 | 17 | 100.0% |
| MRT204 · April 2025 (Regular) | 25 | 25 | 100.0% |
| MRT204 · January 2024 (Supplementary) | 10 | 9 | 111.1% |
| MRT204 · January 2026 (Supplementary) | 20 | 19 | 105.3% |
| MRT204 · July 2021 (Regular) | 12 | 12 | 100.0% |
| MRT204 · June 2022 (Regular) | 18 | 18 | 100.0% |
| MRT204 · June 2023 (Regular) | 17 | 17 | 100.0% |
| MRT204 · June 2023 (Supplementary) | 25 | 20 | 125.0% |
| MRT204 · May 2024 (Regular) | 13 | 13 | 100.0% |
| MRT204 · May 2026 (Supplementary) | 26 | 26 | 100.0% |
| MRT205 · December 2020 (Regular) | 27 | 27 | 100.0% |
| MRT205 · December 2021 (Regular) | 21 | 21 | 100.0% |
| MRT205 · December 2022 (Regular) | 15 | 15 | 100.0% |
| MRT205 · December 2023 (Regular) | 19 | 19 | 100.0% |
| MRT205 · December 2025 (Supplementary) | 20 | 18 | 111.1% |
| MRT205 · June 2024 (Supplementary) | 26 | 26 | 100.0% |
| MRT205 · June 2026 (Supplementary) | 21 | 21 | 100.0% |
| MRT205 · May 2025 (Regular) | 22 | 22 | 100.0% |
| MRT205 · November 2024 (Regular) | 12 | 12 | 100.0% |
| MRT206 · April 2025 (Regular) | 25 | 25 | 100.0% |
| MRT206 · January 2024 (Supplementary) | 19 | 16 | 118.8% |
| MRT206 · January 2026 (Supplementary) | 30 | 30 | 100.0% |
| MRT206 · July 2021 (Regular) | 19 | 19 | 100.0% |
| MRT206 · June 2022 (Regular) | 24 | 24 | 100.0% |
| MRT206 · June 2023 (Regular) | 16 | 16 | 100.0% |
| MRT206 · June 2023 (Supplementary) | 26 | 25 | 104.0% |
| MRT206 · May 2024 (Regular) | 10 | 10 | 100.0% |
| MRT206 · May 2026 (Supplementary) | 26 | 26 | 100.0% |
| MRT281 · December 2020 (Regular) | 12 | 12 | 100.0% |
| MRT281 · December 2022 (Regular) | 14 | 15 | 93.3% |
| MRT281 · December 2023 (Regular) | 0 | 14 | 0.0% |
| MRT281 · December 2024 (Regular) | 14 | 14 | 100.0% |
| MRT282 · July 2021 (Regular) | 17 | 20 | 85.0% |
| MRT282 · May 2025 (Regular) | 23 | 26 | 88.5% |
| MRT292 · May 2025 (Regular) | 20 | 21 | 95.2% |
| MRT294 · July 2021 (Regular) | 10 | 10 | 100.0% |
| MRT294 · June 2023 (Regular) | 17 | 18 | 94.4% |
| MRT301 · June 2026 (Supplementary) | 26 | 25 | 104.0% |
| MRT302 · January 2024 (Supplementary) | 23 | 19 | 121.1% |
| MRT302 · June 2022 (Regular) | 7 | 7 | 100.0% |
| MRT302 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MRT302 · May 2023 (Supplementary) | 21 | 20 | 105.0% |
| MRT302 · May 2024 (Regular) | 22 | 22 | 100.0% |
| MRT303 · December 2021 (Regular) | 20 | 20 | 100.0% |
| MRT303 · December 2022 (Regular) | 15 | 15 | 100.0% |
| MRT303 · December 2023 (Regular) | 20 | 19 | 105.3% |
| MRT303 · June 2024 (Supplementary) | 30 | 27 | 111.1% |
| MRT303 · June 2026 (Supplementary) | 27 | 24 | 112.5% |
| MRT303 · May 2025 (Supplementary) | 22 | 22 | 100.0% |
| MRT303 · November 2024 (Regular) | 22 | 21 | 104.8% |
| MRT303 · November 2025 (Regular) | 24 | 24 | 100.0% |
| MRT304 · December 2025 (Supplementary) | 19 | 17 | 111.8% |
| MRT304 · January 2024 (Supplementary) | 24 | 23 | 104.3% |
| MRT304 · June 2022 (Regular) | 25 | 25 | 100.0% |
| MRT304 · June 2023 (Regular) | 10 | 10 | 100.0% |
| MRT304 · May 2023 (Supplementary) | 27 | 25 | 108.0% |
| MRT304 · May 2024 (Regular) | 9 | 9 | 100.0% |
| MRT305 · December 2021 (Regular) | 11 | 11 | 100.0% |
| MRT305 · December 2022 (Regular) | 24 | 24 | 100.0% |
| MRT305 · December 2023 (Regular) | 17 | 17 | 100.0% |
| MRT305 · June 2026 (Supplementary) | 24 | 21 | 114.3% |
| MRT305 · May 2025 (Regular) | 30 | 30 | 100.0% |
| MRT305 · November 2024 (Regular) | 27 | 27 | 100.0% |
| MRT305 · November 2025 (Regular) | 24 | 24 | 100.0% |
| MRT306 · April 2025 (Regular) | 28 | 28 | 100.0% |
| MRT306 · December 2025 (Supplementary) | 19 | 19 | 100.0% |
| MRT306 · January 2024 (Supplementary) | 23 | 20 | 115.0% |
| MRT306 · June 2022 (Regular) | 24 | 24 | 100.0% |
| MRT306 · June 2023 (Regular) | 11 | 11 | 100.0% |
| MRT306 · May 2023 (Supplementary) | 23 | 22 | 104.5% |
| MRT306 · May 2024 (Regular) | 20 | 20 | 100.0% |
| MRT307 · December 2021 (Regular) | 12 | 12 | 100.0% |
| MRT307 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MRT307 · December 2023 (Regular) | 16 | 16 | 100.0% |
| MRT307 · June 2026 (Supplementary) | 6 | 5 | 120.0% |
| MRT307 · May 2025 (Supplementary) | 20 | 18 | 111.1% |
| MRT307 · November 2024 (Regular) | 15 | 15 | 100.0% |
| MRT307 · November 2025 (Regular) | 27 | 27 | 100.0% |
| MRT312 · June 2022 (Regular) | 0 | 20 | 0.0% |
| MRT322 · April 2025 (Regular) | 21 | 21 | 100.0% |
| MRT322 · December 2025 (Supplementary) | 19 | 18 | 105.6% |
| MRT322 · January 2024 (Supplementary) | 2 | 2 | 100.0% |
| MRT322 · June 2022 (Regular) | 14 | 14 | 100.0% |
| MRT322 · June 2023 (Regular) | 11 | 11 | 100.0% |
| MRT322 · May 2024 (Regular) | 11 | 11 | 100.0% |
| MRT342 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MRT342 · May 2024 (Supplementary) | 25 | 24 | 104.2% |
| MRT393 · December 2024 (Regular) | 26 | 28 | 92.9% |
| MRT395 · December 2021 (Regular) | 14 | 21 | 66.7% |
| MRT395 · December 2023 (Regular) | 10 | 14 | 71.4% |
| MRT396 · June 2024 (Regular) | 0 | 10 | 0.0% |
| MRT401 · April 2025 (Supplementary) | 20 | 20 | 100.0% |
| MRT401 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MRT401 · December 2023 (Regular) | 24 | 24 | 100.0% |
| MRT401 · May 2024 (Supplementary) | 16 | 15 | 106.7% |
| MRT401 · November 2024 (Regular) | 15 | 15 | 100.0% |
| MRT401 · November 2025 (Regular) | 2 | 2 | 100.0% |
| MRT402 · June 2023 (Regular) | 14 | 14 | 100.0% |
| MRT402 · May 2024 (Regular) | 12 | 12 | 100.0% |
| MRT402 · September 2025 (Supplementary) | 29 | 27 | 107.4% |
| MRT414 · May 2024 (Regular) | 7 | 12 | 58.3% |
| MRT428 · June 2023 (Regular) | 22 | 22 | 100.0% |
| MRT428 · May 2024 (Regular) | 14 | 14 | 100.0% |
| MRT433 · April 2025 (Supplementary) | 10 | 10 | 100.0% |
| MRT433 · December 2022 (Regular) | 10 | 10 | 100.0% |
| MRT433 · December 2023 (Regular) | 10 | 10 | 100.0% |
| MRT433 · May 2023 (Supplementary) | 10 | 10 | 100.0% |
| MRT433 · May 2026 (Supplementary) | 20 | 19 | 105.3% |
| MRT433 · November 2024 (Regular) | 16 | 16 | 100.0% |
| MRT433 · November 2025 (Regular) | 7 | 7 | 100.0% |
| MRT434 · June 2023 (Regular) | 25 | 25 | 100.0% |
| MRT434 · May 2024 (Regular) | 18 | 18 | 100.0% |
| MRT453 · December 2023 (Regular) | 16 | 16 | 100.0% |
| MRT453 · May 2024 (Supplementary) | 10 | 7 | 142.9% |
| MRT456 · June 2023 (Regular) | 15 | 15 | 100.0% |
| MRT456 · May 2024 (Regular) | 18 | 18 | 100.0% |
| PBADT304 · May 2026 (Supplementary) | 9 | 9 | 100.0% |
| PBCCT304 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PBCCT304 · November 2025 (Regular) | 2 | 2 | 100.0% |
| PBCET304 · May 2026 (Supplementary) | 9 | 7 | 128.6% |
| PBCET304 · November 2025 (Regular) | 19 | 19 | 100.0% |
| PBCST304 · May 2026 (Supplementary) | 8 | 8 | 100.0% |
| PBCST304 · November 2025 (Regular) | 6 | 6 | 100.0% |
| PBECT304 · May 2026 (Supplementary) | 7 | 7 | 100.0% |
| PBECT304 · November 2025 (Regular) | 10 | 10 | 100.0% |
| PBEET304 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PBEET304 · November 2025 (Regular) | 9 | 9 | 100.0% |
| PBMET304 · November 2025 (Regular) | 22 | 22 | 100.0% |
| PCAIT302 · May 2026 (Supplementary) | 9 | 8 | 112.5% |
| PCAIT302 · November 2025 (Regular) | 9 | 9 | 100.0% |
| PCCET205 · May 2025 (Regular) | 0 | 20 | 0.0% |
| PCCET302 · May 2026 (Supplementary) | 10 | 10 | 100.0% |
| PCCET302 · November 2025 (Regular) | 20 | 20 | 100.0% |
| PCCET303 · May 2026 (Supplementary) | 9 | 8 | 112.5% |
| PCCET303 · November 2025 (Regular) | 16 | 16 | 100.0% |
| PCCST205 · May 2025 (Regular) | 0 | 25 | 0.0% |
| PCCST302 · May 2026 (Supplementary) | 9 | 8 | 112.5% |
| PCCST302 · November 2025 (Regular) | 2 | 2 | 100.0% |
| PCCST303 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PCCST303 · November 2025 (Regular) | 7 | 7 | 100.0% |
| PCECT205 · May 2025 (Regular) | 0 | 22 | 0.0% |
| PCECT302 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PCECT302 · November 2025 (Regular) | 21 | 21 | 100.0% |
| PCECT303 · May 2026 (Supplementary) | 9 | 9 | 100.0% |
| PCECT303 · November 2025 (Regular) | 24 | 24 | 100.0% |
| PCEET205 · May 2025 (Regular) | 0 | 21 | 0.0% |
| PCEET302 · May 2026 (Supplementary) | 11 | 11 | 100.0% |
| PCEET302 · November 2025 (Regular) | 27 | 27 | 100.0% |
| PCEET303 · May 2026 (Supplementary) | 10 | 10 | 100.0% |
| PCEET303 · November 2025 (Regular) | 27 | 27 | 100.0% |
| PCMET205 · May 2025 (Regular) | 1 | 22 | 4.5% |
| PCMRT205 · May 2025 (Regular) | 0 | 8 | 0.0% |
| PCMRT302 · November 2025 (Regular) | 8 | 8 | 100.0% |
| PCMRT303 · November 2025 (Regular) | 10 | 10 | 100.0% |
| PH100 · April 2018 (Regular) | 0 | 48 | 0.0% |
| PH100 · December 2017 (Regular) | 0 | 48 | 0.0% |
| PH100 · December 2018 (Regular) | 0 | 60 | 0.0% |
| PH100 · May 2019 (Regular) | 0 | 54 | 0.0% |
| PHT100 · December 2019 (Regular) | 156 | 156 | 100.0% |
| PHT100 · December 2020 (Regular) | 144 | 144 | 100.0% |
| PHT100 · December 2021 (Regular) | 132 | 132 | 100.0% |
| PHT100 · December 2022 (Regular) | 108 | 108 | 100.0% |
| PHT100 · December 2023 (Regular) | 90 | 90 | 100.0% |
| PHT100 · July 2021 (Regular) | 150 | 150 | 100.0% |
| PHT100 · June 2023 (Regular) | 132 | 132 | 100.0% |
| PHT100 · May 2024 (Regular) | 162 | 162 | 100.0% |
| PHT110 · December 2023 (Regular) | 30 | 30 | 100.0% |
| PHT110 · July 2021 (Regular) | 66 | 75 | 88.0% |
| PHT110 · June 2022 (Regular) | 45 | 45 | 100.0% |
| PHT110 · June 2023 (Regular) | 21 | 66 | 31.8% |
| PHT110 · May 2024 (Regular) | 69 | 69 | 100.0% |
| RAT201 · December 2021 (Regular) | 9 | 9 | 100.0% |
| RAT201 · December 2022 (Regular) | 27 | 27 | 100.0% |
| RAT201 · December 2023 (Regular) | 7 | 7 | 100.0% |
| RAT201 · December 2025 (Supplementary) | 29 | 24 | 120.8% |
| RAT201 · June 2024 (Supplementary) | 23 | 21 | 109.5% |
| RAT201 · June 2026 (Supplementary) | 29 | 27 | 107.4% |
| RAT201 · May 2025 (Regular) | 8 | 8 | 100.0% |
| RAT201 · November 2024 (Regular) | 10 | 10 | 100.0% |
| RAT202 · April 2025 (Regular) | 12 | 12 | 100.0% |
| RAT202 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| RAT202 · January 2026 (Supplementary) | 29 | 27 | 107.4% |
| RAT202 · June 2022 (Regular) | 10 | 10 | 100.0% |
| RAT202 · June 2023 (Regular) | 10 | 10 | 100.0% |
| RAT202 · June 2023 (Supplementary) | 14 | 14 | 100.0% |
| RAT202 · May 2024 (Regular) | 9 | 9 | 100.0% |
| RAT202 · May 2026 (Supplementary) | 14 | 13 | 107.7% |
| RAT203 · December 2021 (Regular) | 13 | 12 | 108.3% |
| RAT203 · December 2022 (Regular) | 12 | 12 | 100.0% |
| RAT203 · December 2023 (Regular) | 13 | 13 | 100.0% |
| RAT203 · December 2025 (Supplementary) | 27 | 27 | 100.0% |
| RAT203 · June 2026 (Supplementary) | 19 | 18 | 105.6% |
| RAT203 · May 2025 (Regular) | 18 | 18 | 100.0% |
| RAT203 · November 2024 (Regular) | 11 | 11 | 100.0% |
| RAT204 · January 2024 (Supplementary) | 16 | 14 | 114.3% |
| RAT204 · June 2022 (Regular) | 22 | 22 | 100.0% |
| RAT204 · June 2023 (Regular) | 22 | 22 | 100.0% |
| RAT204 · May 2024 (Regular) | 10 | 10 | 100.0% |
| RAT205 · December 2021 (Regular) | 18 | 18 | 100.0% |
| RAT205 · December 2022 (Regular) | 14 | 14 | 100.0% |
| RAT205 · December 2023 (Regular) | 13 | 13 | 100.0% |
| RAT205 · December 2025 (Supplementary) | 21 | 20 | 105.0% |
| RAT205 · June 2024 (Supplementary) | 17 | 16 | 106.2% |
| RAT205 · June 2026 (Supplementary) | 24 | 23 | 104.3% |
| RAT205 · May 2025 (Regular) | 24 | 24 | 100.0% |
| RAT205 · November 2024 (Regular) | 14 | 13 | 107.7% |
| RAT206 · April 2025 (Regular) | 23 | 21 | 109.5% |
| RAT206 · January 2024 (Supplementary) | 14 | 11 | 127.3% |
| RAT206 · January 2026 (Supplementary) | 24 | 22 | 109.1% |
| RAT206 · June 2022 (Regular) | 17 | 17 | 100.0% |
| RAT206 · June 2023 (Regular) | 13 | 13 | 100.0% |
| RAT206 · June 2023 (Supplementary) | 31 | 28 | 110.7% |
| RAT206 · May 2024 (Regular) | 19 | 19 | 100.0% |
| RAT206 · May 2026 (Supplementary) | 30 | 28 | 107.1% |
| RAT281 · December 2021 (Regular) | 22 | 22 | 100.0% |
| RAT281 · December 2023 (Regular) | 13 | 13 | 100.0% |
| RAT281 · December 2024 (Regular) | 26 | 27 | 96.3% |
| RAT281 · Decembet 2022 (Regular) | 23 | 23 | 100.0% |
| RAT282 · June 2022 (Regular) | 17 | 18 | 94.4% |
| RAT282 · June 2023 (Regular) | 22 | 22 | 100.0% |
| RAT282 · May 2025 (Regular) | 1 | 13 | 7.7% |
| RAT292 · June 2023 (Regular) | 16 | 16 | 100.0% |
| RAT301 · December 2022 (Regular) | 22 | 22 | 100.0% |
| RAT301 · December 2023 (Regular) | 27 | 26 | 103.8% |
| RAT301 · May 2025 (Supplementary) | 31 | 31 | 100.0% |
| RAT301 · November 2024 (Regular) | 29 | 29 | 100.0% |
| RAT301 · November 2025 (Regular) | 30 | 30 | 100.0% |
| RAT302 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| RAT302 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| RAT302 · June 2023 (Regular) | 21 | 21 | 100.0% |
| RAT302 · May 2024 (Regular) | 20 | 20 | 100.0% |
| RAT303 · December 2022 (Regular) | 16 | 16 | 100.0% |
| RAT303 · December 2023 (Regular) | 10 | 10 | 100.0% |
| RAT303 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| RAT303 · June 2026 (Supplementary) | 28 | 25 | 112.0% |
| RAT303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| RAT303 · November 2024 (Regular) | 15 | 15 | 100.0% |
| RAT303 · November 2025 (Regular) | 31 | 31 | 100.0% |
| RAT304 · December 2025 (Supplementary) | 18 | 18 | 100.0% |
| RAT304 · January 2024 (Supplementary) | 25 | 24 | 104.2% |
| RAT304 · June 2023 (Regular) | 20 | 20 | 100.0% |
| RAT304 · May 2024 (Regular) | 10 | 10 | 100.0% |
| RAT305 · December 2022 (Regular) | 27 | 27 | 100.0% |
| RAT305 · December 2023 (Regular) | 30 | 30 | 100.0% |
| RAT305 · June 2026 (Supplementary) | 26 | 25 | 104.0% |
| RAT305 · November 2024 (Regular) | 15 | 15 | 100.0% |
| RAT306 · April 2025 (Regular) | 24 | 24 | 100.0% |
| RAT306 · December 2025 (Supplementary) | 19 | 19 | 100.0% |
| RAT306 · January 2024 (Supplementary) | 18 | 16 | 112.5% |
| RAT306 · June 2023 (Regular) | 17 | 16 | 106.2% |
| RAT306 · May 2024 (Regular) | 16 | 16 | 100.0% |
| RAT307 · December 2022 (Regular) | 12 | 12 | 100.0% |
| RAT307 · December 2023 (Regular) | 12 | 12 | 100.0% |
| RAT307 · June 2026 (Supplementary) | 16 | 16 | 100.0% |
| RAT307 · May 2025 (Supplementary) | 17 | 17 | 100.0% |
| RAT307 · November 2024 (Regular) | 9 | 9 | 100.0% |
| RAT307 · November 2025 (Regular) | 30 | 30 | 100.0% |
| RAT312 · January 2024 (Supplementary) | 26 | 21 | 123.8% |
| RAT312 · June 2023 (Regular) | 22 | 22 | 100.0% |
| RAT312 · May 2024 (Regular) | 24 | 23 | 104.3% |
| RAT342 · April 2025 (Regular) | 29 | 29 | 100.0% |
| RAT342 · December 2025 (Supplementary) | 21 | 19 | 110.5% |
| RAT342 · May 2024 (Regular) | 26 | 26 | 100.0% |
| RAT393 · December 2023 (Regular) | 10 | 12 | 83.3% |
| RAT401 · December 2023 (Regular) | 14 | 14 | 100.0% |
| RAT401 · May 2024 (Supplementary) | 30 | 27 | 111.1% |
| RAT401 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| RAT401 · November 2024 (Regular) | 25 | 25 | 100.0% |
| RAT401 · November 2025 (Regular) | 29 | 29 | 100.0% |
| RAT402 · August 2024 (Supplementary) | 10 | 8 | 125.0% |
| RAT402 · May 2024 (Regular) | 15 | 15 | 100.0% |
| RAT416 · May 2024 (Regular) | 0 | 10 | 0.0% |
| RAT418 · August 2024 (Supplementary) | 14 | 13 | 107.7% |
| RAT418 · May 2024 (Regular) | 21 | 21 | 100.0% |
| RAT423 · December 2023 (Regular) | 17 | 17 | 100.0% |
| RAT423 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| RAT433 · November 2025 (Regular) | 26 | 27 | 96.3% |
| RAT454 · May 2024 (Regular) | 12 | 12 | 100.0% |
| RAT473 · November 2024 (Regular) | 19 | 19 | 100.0% |
| UCEST105 · May 2025 (Regular) | 0 | 29 | 0.0% |
| UCEST206 · May 2025 (Regular) | 0 | 5 | 0.0% |
| UCHUT346 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| UCHUT347 · May 2026 (Supplementary) | 7 | 7 | 100.0% |
| UCHUT347 · November 2025 (Regular) | 18 | 18 | 100.0% |

## Checkpoint

- Last processed batch: 1
- Last batch file: batch-0001.json
- Updated at: 2026-12-25T11:37:04.838221+00:00
- Generator: SubQ Savant 1.4 (OpenCode)

## Notes

- Only schemes/branches with verified curriculum and papers can be answered;
  2016 and 2024 scheme papers are not yet in the dataset.
- Answers are AI-assisted model answers, not official KTU answer keys.
- Coverage is never rounded up: unanswered questions keep the percentage below 100.
