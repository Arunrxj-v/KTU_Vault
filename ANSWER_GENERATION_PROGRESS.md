# Answer Generation Progress

Updated: 2026-12-29 14:34 UTC

Answers are authored during content preparation and stored permanently in
PostgreSQL. The running application never calls an AI model: "See Answer"
only reveals stored content.

## Overall

| Metric | Value |
|---|---|
| Total eligible questions | 58429 |
| Questions with stored answers | 55219 |
| Answer coverage | **94.5%** |
| Answers requiring review | 0 |
| Human-reviewed answers | 0 |
| Remaining unanswered | 3210 |
| Predicted questions answered | 892 / 921 (96.9%) |
| Open review jobs | 9005 |

## Scheme coverage

| Scheme | Answered | Eligible | Coverage |
|---|---|---|---|
| 2016 | 35180 | 37239 | 94.5% |
| 2019 | 43956 | 44937 | 97.8% |
| 2024 | 1173 | 1362 | 86.1% |

## Branch coverage

| Branch | Answered | Eligible | Coverage |
|---|---|---|---|
| Artificial Intelligence and Data Science | 5252 | 5311 | 98.9% |
| CSE (Cyber Security) | 1507 | 1557 | 96.8% |
| Civil Engineering | 11401 | 11805 | 96.6% |
| Civil Transportation Engineering | 52 | 99 | 52.5% |
| Computer Science and Engineering | 14749 | 15370 | 96.0% |
| Electrical and Electronics Engineering | 11978 | 12424 | 96.4% |
| Electronics and Communication Engineering | 10907 | 11443 | 95.3% |
| Mechanical Engineering | 11596 | 12251 | 94.7% |
| Mechanical Engineering (Industrial Automation & Robotics) | 73 | 101 | 72.3% |
| Mechatronics Engineering | 8337 | 8677 | 96.1% |
| Robotics and Automation | 4457 | 4500 | 99.0% |

## Subject coverage

| Subject | Answered | Eligible | Coverage |
|---|---|---|---|
| 221ECE050 Sustainable Transportation | 0 | 10 | 0.0% |
| 221ECE056 Geoinformatics In Transportation Engineering | 0 | 14 | 0.0% |
| 221ECS002 Cloud Computing | 2 | 11 | 18.2% |
| 221ECS006 Advanced Computer Networks | 5 | 14 | 35.7% |
| 221EME036 Composite Materials | 1 | 13 | 7.7% |
| 221EME042 Production & Operations Management | 11 | 12 | 91.7% |
| 221EME043 Soft Computing Techniques | 7 | 7 | 100.0% |
| 221EME044 Nano And Micro Manufacturing | 2 | 4 | 50.0% |
| 221TCE004 Traffic Engineering | 0 | 5 | 0.0% |
| 221TCE009 Urban Transportation Planning | 18 | 21 | 85.7% |
| 221TCE010 Analysis And Design Of Pavement Systems | 0 | 12 | 0.0% |
| 221TCE100 Probability And Statistics | 34 | 37 | 91.9% |
| 221TCS001 Advanced Database Management | 21 | 30 | 70.0% |
| 221TCS002 Foundations Of Computer Science | 21 | 21 | 100.0% |
| 221TCS100 Advanced Machine Learning | 13 | 21 | 61.9% |
| 221TME007 Robotics And Automation | 11 | 16 | 68.8% |
| 221TME008 Cadcam | 17 | 24 | 70.8% |
| 221TME100 Computational Methods For Engineers | 24 | 25 | 96.0% |
| ADT301 Foundations Of Data Science | 149 | 152 | 98.0% |
| ADT302 Concepts In Big Data Analytics | 70 | 67 | 104.5% |
| ADT402 Business Analytics | 63 | 80 | 78.8% |
| ADT453 Information Extraction And Retrieval | 71 | 71 | 100.0% |
| AE306 Digital Signal Processing | 14 | 14 | 100.0% |
| AET206 Measurements And Instrumentation | 0 | 32 | 0.0% |
| AIT304 Robotics And Intelligent System | 102 | 103 | 99.0% |
| AIT307 Introduction To Artificial Intelligence | 123 | 118 | 104.2% |
| AIT322 Concepts In Computer Graphics And Image Processing | 103 | 103 | 100.0% |
| AIT362 Programming In R | 99 | 107 | 92.5% |
| AIT401 Foundations Of Deep Learning | 101 | 98 | 103.1% |
| AIT426 Mining Of Massive Datasets | 32 | 32 | 100.0% |
| AMT305 Introduction To Machine Learning | 318 | 314 | 101.3% |
| AMT416 Human Computer Interaction | 48 | 48 | 100.0% |
| AO401 Computational Fluid Dynamics | 19 | 18 | 105.6% |
| AO403 Aircraft Systems And Instruments | 2 | 2 | 100.0% |
| AO405 Finite Element Methods | 21 | 25 | 84.0% |
| BE100 Be 100 Engineering Mechanics | 210 | 210 | 100.0% |
| BE101 01 Introduction To Civil Engineering | 300 | 306 | 98.0% |
| BE102 Be 102 Design And Engineering | 132 | 126 | 104.8% |
| BE103 Be 103 Introduction To Sustainable Engineering | 336 | 330 | 101.8% |
| BE110 Engineering Graphics | 102 | 162 | 63.0% |
| BM362 Mechatronics | 4 | 4 | 100.0% |
| BT362 Sustainable Energy Processes | 534 | 660 | 80.9% |
| CCT292 Secure Mobile Application Development | 10 | 28 | 35.7% |
| CCT304 Cyber Forensics | 21 | 21 | 100.0% |
| CCT305 Systems & Network Security | 48 | 46 | 104.3% |
| CCT307 Applied Cryptography | 27 | 27 | 100.0% |
| CCT352 Malware Forensics | 1 | 18 | 5.6% |
| CCT394 Wireless And Email Security | 1 | 16 | 6.2% |
| CE100 Basics Of Civil Engineering | 318 | 438 | 72.6% |
| CE201 Mechanics Of Solids | 168 | 165 | 101.8% |
| CE202 Structural Analysis-I | 96 | 96 | 100.0% |
| CE203 Fluid Mechanics-I | 196 | 199 | 98.5% |
| CE204 Construction Technology | 90 | 89 | 101.1% |
| CE205 Engineering Geology | 137 | 136 | 100.7% |
| CE206 Fluid Mechanics Ii | 161 | 176 | 91.5% |
| CE207 Surveying | 169 | 162 | 104.3% |
| CE208 Geotechnical Engineering I | 171 | 162 | 105.6% |
| CE301 Design Of Concrete Structures I | 140 | 140 | 100.0% |
| CE302 Design Of Hydraulic Structures | 117 | 126 | 92.9% |
| CE303 Structural Analysis -Ii | 80 | 80 | 100.0% |
| CE304 Design Of Concrete Structures-Ii | 90 | 89 | 101.1% |
| CE305 Geotechnical Engineering-Ii | 217 | 212 | 102.4% |
| CE306 Computer Programming And Computational Techniques | 121 | 121 | 100.0% |
| CE307 Geomatics | 174 | 172 | 101.2% |
| CE308 Transportation Engineering-1 | 162 | 166 | 97.6% |
| CE309 Water Resources Engineering | 176 | 170 | 103.5% |
| CE352 Comprehensive Exam | 80 | 80 | 100.0% |
| CE361 Advanced Concrete Technology | 40 | 52 | 76.9% |
| CE362 Ground Improvement Techniques | 84 | 84 | 100.0% |
| CE365 Functional Design Of Buildings | 115 | 125 | 92.0% |
| CE366 Traffic Engineering And Management | 83 | 81 | 102.5% |
| CE371 Environment And Pollution | 97 | 97 | 100.0% |
| CE372 Engineering Hydrology | 21 | 21 | 100.0% |
| CE374 Ce 374 Air Quality Management | 33 | 38 | 86.8% |
| CE401 Design Of Steel Structures | 149 | 152 | 98.0% |
| CE402 Environmental Engineering-Ii | 126 | 121 | 104.1% |
| CE403 Structural Analysis-Iii | 144 | 143 | 100.7% |
| CE404 Civil Engineering Project Management | 114 | 112 | 101.8% |
| CE405 Environmental Engineering-I | 176 | 173 | 101.7% |
| CE407 Transportation Engineering-I | 147 | 146 | 100.7% |
| CE409 Quantity Surveying And Valuation | 120 | 109 | 110.1% |
| CE462 Town And Country Planning | 6 | 6 | 100.0% |
| CE465 Geo-Environmental Engineering | 74 | 73 | 101.4% |
| CE467 Highway Pavement Design | 17 | 17 | 100.0% |
| CE469 Environmental Impact Assessment | 72 | 81 | 88.9% |
| CE473 Advanced Computational Techniques And Optimization | 66 | 64 | 103.1% |
| CE474 Municipal Solid Waste Management | 80 | 75 | 106.7% |
| CE482 Environmental Impact Assessment | 300 | 300 | 100.0% |
| CE488 Disaster Management | 102 | 101 | 101.0% |
| CET201 Mechanics Of Solids | 170 | 168 | 101.2% |
| CET202 Engineering Geology | 209 | 201 | 104.0% |
| CET203 Fluid Mechanics And Hydraulics | 144 | 143 | 100.7% |
| CET204 Geotechnical Engineering-1 | 172 | 171 | 100.6% |
| CET205 Surveying & Geomatics | 171 | 171 | 100.0% |
| CET206 Transportation Engineering | 231 | 230 | 100.4% |
| CET294 Pavement Construction And Management | 15 | 15 | 100.0% |
| CET296 Geographical Information Systems | 44 | 43 | 102.3% |
| CET301 Structural Analysis-I | 145 | 140 | 103.6% |
| CET302 Structural Analysis-Ii | 80 | 77 | 103.9% |
| CET303 Design Of Concrete Structures | 174 | 187 | 93.0% |
| CET304 Environmental Engineering | 127 | 134 | 94.8% |
| CET305 Geotechnical Engineering-Ii | 185 | 201 | 92.0% |
| CET306 Design Of Hydraulic Structures | 103 | 102 | 101.0% |
| CET307 Hydrology & Water Resources Engineering | 156 | 155 | 100.6% |
| CET309 Construction Technology And Management | 159 | 154 | 103.2% |
| CET332 Traffic Engineering And Management | 52 | 59 | 88.1% |
| CET352 Advanced Concrete Technology | 87 | 90 | 96.7% |
| CET362 Environmental Impact Assessment | 96 | 96 | 100.0% |
| CET395 Transportation Systems Management | 25 | 25 | 100.0% |
| CET396 Earth And Earth Retaining Structures | 21 | 21 | 100.0% |
| CET401 Design Of Steel Structures | 121 | 129 | 93.8% |
| CET402 Quantity Surveying And Valuation | 84 | 79 | 106.3% |
| CET415 Environmental Impact Assessment | 162 | 161 | 100.6% |
| CET423 Ground Improvement Techniques | 176 | 198 | 88.9% |
| CET436 Transportation Planning | 0 | 19 | 0.0% |
| CET438 Airport | 21 | 20 | 105.0% |
| CET445 Natural Disasters And Mitigation | 98 | 99 | 99.0% |
| CET453 Construction Planning And Management | 66 | 69 | 95.7% |
| CET454 Construction Methods And Equipment | 15 | 13 | 115.4% |
| CET456 Repair And Rehabilitation Of Buildings | 95 | 106 | 89.6% |
| CET458 Sustainable Construction | 102 | 98 | 104.1% |
| CET464 Air Quality Management | 118 | 115 | 102.6% |
| CET468 Climate Change And Sustainability | 31 | 29 | 106.9% |
| CET476 Building Services | 1 | 21 | 4.8% |
| CET499 Environmental Pollution Control Techniques | 19 | 19 | 100.0% |
| CH307 Computer Programming In C++ | 12 | 12 | 100.0% |
| CH401 Transport Phenomena In Processes | 10 | 10 | 100.0% |
| CH403 Process Instrumentation | 10 | 10 | 100.0% |
| CH407 Biochemical Engineering | 10 | 9 | 111.1% |
| CH409 Organic Chemical Technology | 10 | 10 | 100.0% |
| CH467 Process Modeling And Simulation | 8 | 8 | 100.0% |
| CHT204 Heat Transfer Operations | 1 | 12 | 8.3% |
| CS100 Computer Programming | 246 | 240 | 102.5% |
| CS201 Discrete Computational Structures | 254 | 247 | 102.8% |
| CS202 Computer Organisation And Architecture(Cs | 124 | 115 | 107.8% |
| CS203 Switching Theory And Logic Design | 160 | 148 | 108.1% |
| CS204 Operating Systems(Cs) | 163 | 156 | 104.5% |
| CS205 Data Structures | 204 | 199 | 102.5% |
| CS206 Object Oriented Design And Programming(Cs) | 224 | 215 | 104.2% |
| CS207 Electronic Devices And Circuits | 193 | 214 | 90.2% |
| CS208 Principles Of Database Design(Cs | 206 | 194 | 106.2% |
| CS301 Theory Of Computation | 162 | 158 | 102.5% |
| CS302 Design And Analysis Of Algorithms | 124 | 117 | 106.0% |
| CS303 System Software | 151 | 148 | 102.0% |
| CS304 Compiler Design | 138 | 136 | 101.5% |
| CS305 Microprocessors And Microcontrollers | 137 | 144 | 95.1% |
| CS306 Computer Networks | 160 | 154 | 103.9% |
| CS307 Data Communication | 208 | 204 | 102.0% |
| CS308 Software Engineering And Project Management | 156 | 208 | 75.0% |
| CS309 Graph Theory And Combinatorics | 101 | 105 | 96.2% |
| CS352 Comprehensive Exam | 149 | 141 | 105.7% |
| CS361 Soft Computing | 178 | 172 | 103.5% |
| CS364 Mobile Computing | 90 | 86 | 104.7% |
| CS365 Cs 365 Optimization Techniqes | 77 | 75 | 102.7% |
| CS366 Natural Language Processing | 55 | 51 | 107.8% |
| CS367 Logic For Computer Science | 142 | 162 | 87.7% |
| CS368 Web Technologies | 190 | 192 | 99.0% |
| CS372 Cs 372 High Performance Computing | 17 | 17 | 100.0% |
| CS401 Computer Graphics | 229 | 226 | 101.3% |
| CS402 Data Mining And Warehousing | 167 | 174 | 96.0% |
| CS403 Programming Paradigms | 210 | 232 | 90.5% |
| CS404 Embedded Systems | 190 | 194 | 97.9% |
| CS405 Computer System Architecture | 215 | 213 | 100.9% |
| CS407 Distributed Computing | 229 | 238 | 96.2% |
| CS409 Cryptography And Network Security | 212 | 204 | 103.9% |
| CS463 Digital Image Processing | 44 | 39 | 112.8% |
| CS465 Bioinformatics | 183 | 178 | 102.8% |
| CS467 Machine Learning | 197 | 192 | 102.6% |
| CS468 Cloud Computing | 79 | 76 | 103.9% |
| CS472 Principles Of Information Security | 192 | 168 | 114.3% |
| CST201 Data Structures | 388 | 382 | 101.6% |
| CST202 Computerorganis Ation And Architecture | 196 | 195 | 100.5% |
| CST203 Logic System Design | 184 | 177 | 104.0% |
| CST204 Database Management Systems | 180 | 181 | 99.4% |
| CST205 Objectoriented Programming Using Java | 218 | 223 | 97.8% |
| CST206 Operating Systems | 182 | 182 | 100.0% |
| CST281 Object Oriented Programming | 87 | 128 | 68.0% |
| CST282 Programming Methodologies | 0 | 35 | 0.0% |
| CST283 Python For Machine Learning | 63 | 95 | 66.3% |
| CST284 Mathematics For Machine Learning | 70 | 168 | 41.7% |
| CST285 Data Communication | 22 | 23 | 95.7% |
| CST292 Number Theory | 60 | 87 | 69.0% |
| CST294 Computational Fundamentals For Machine Learning | 36 | 51 | 70.6% |
| CST301 Formal Languages And Automata Theory | 181 | 179 | 101.1% |
| CST302 Compiler Design | 151 | 146 | 103.4% |
| CST303 Computer Networks | 196 | 205 | 95.6% |
| CST304 Computer Graphics And Image Processing | 131 | 135 | 97.0% |
| CST305 System Software | 184 | 182 | 101.1% |
| CST306 Algorithm Analysis And Design | 122 | 125 | 97.6% |
| CST307 Microprocessors And Microcontrollers | 198 | 200 | 99.0% |
| CST309 M A N A G E M E N T O F Software Systems | 166 | 168 | 98.8% |
| CST362 Programming In Python | 182 | 178 | 102.2% |
| CST372 Data And Computer Communication | 19 | 19 | 100.0% |
| CST381 Concepts In Software Engineering | 34 | 38 | 89.5% |
| CST382 Introduction To Software Testing | 49 | 55 | 89.1% |
| CST393 Cryptographic Algorithms | 76 | 75 | 101.3% |
| CST394 Network Security | 52 | 58 | 89.7% |
| CST395 Neural Networks And Deep Learning | 27 | 28 | 96.4% |
| CST396 Advanced Topics In Machine Learning | 32 | 32 | 100.0% |
| CST401 Artificial Intelligence | 194 | 185 | 104.9% |
| CST402 Distributed Computing | 168 | 169 | 99.4% |
| CST413 Machine Learning | 360 | 356 | 101.1% |
| CST423 Cloud Computing | 106 | 110 | 96.4% |
| CST426 Clientserver Architecture | 13 | 13 | 100.0% |
| CST428 Blockchain Technologies | 34 | 32 | 106.2% |
| CST433 Security In Computing | 138 | 140 | 98.6% |
| CST438 Image Processing Technique | 86 | 84 | 102.4% |
| CST444 Soft Computing | 99 | 98 | 101.0% |
| CST454 Fuzzy Set Theory And Applications | 96 | 94 | 102.1% |
| CST458 Software Testing | 130 | 130 | 100.0% |
| CST463 Web Programming | 149 | 147 | 101.4% |
| CST464 Embedded Systems | 96 | 98 | 98.0% |
| CST466 Data Mining | 79 | 79 | 100.0% |
| CST468 Bioinformatics | 34 | 32 | 106.2% |
| CST473 Natural Language Processing | 95 | 93 | 102.2% |
| CST476 Mobile Computing | 138 | 140 | 98.6% |
| CY100 Cy 100 Engineering Chemistry | 252 | 690 | 36.5% |
| CYT100 Engineering Chemistry | 1407 | 1407 | 100.0% |
| EC100 Basics Of Electronics Engineering | 0 | 522 | 0.0% |
| EC201 Network Theory | 140 | 134 | 104.5% |
| EC202 Signals & Systems | 151 | 149 | 101.3% |
| EC203 Solid State Devices | 180 | 178 | 101.1% |
| EC204 Analog Integrated Circuits(Ae | 97 | 95 | 102.1% |
| EC205 Electronic Circuits(Ec | 119 | 122 | 97.5% |
| EC206 Computer Organisation | 132 | 135 | 97.8% |
| EC207 Logic Circuit Design | 153 | 152 | 100.7% |
| EC208 Analog Communication Engineering | 100 | 98 | 102.0% |
| EC209 Analog Electronics(Mc) | 294 | 300 | 98.0% |
| EC212 Linear Integrated Circuits And Digital Electronics(Mc) | 222 | 244 | 91.0% |
| EC301 Digital Signal Processing | 155 | 163 | 95.1% |
| EC302 Digital Communication | 112 | 116 | 96.6% |
| EC303 Applied Electromagnetic Theory | 138 | 145 | 95.2% |
| EC304 Vlsi | 127 | 127 | 100.0% |
| EC305 Microprocessors & Microcontrollers | 160 | 172 | 93.0% |
| EC306 Antenna & Wave Propagation | 92 | 103 | 89.3% |
| EC307 Power Electronics & Instrumentation | 188 | 187 | 100.5% |
| EC308 Embedded Systems | 130 | 129 | 100.8% |
| EC312 Object Oriented Programmimng | 130 | 127 | 102.4% |
| EC352 Comprehensive Exam | 40 | 77 | 51.9% |
| EC360 Soft Computing | 31 | 45 | 68.9% |
| EC361 Digital System Design | 32 | 31 | 103.2% |
| EC363 Optimization Techniques | 113 | 108 | 104.6% |
| EC365 Biomedical Engineering | 141 | 140 | 100.7% |
| EC366 Real Time Operating Systems | 5 | 5 | 100.0% |
| EC368 Robotics | 85 | 83 | 102.4% |
| EC370 Digital Image Processing | 144 | 159 | 90.6% |
| EC401 Information Theory & Coding | 203 | 198 | 102.5% |
| EC402 Nanoelectronics | 60 | 57 | 105.3% |
| EC403 Microwave & Radar Engineering | 172 | 170 | 101.2% |
| EC404 Advanced Communication Systems | 102 | 99 | 103.0% |
| EC405 Optical Communication | 153 | 180 | 85.0% |
| EC407 Computer Communication | 105 | 99 | 106.1% |
| EC409 Control Systems | 115 | 130 | 88.5% |
| EC461 Microwave Devices And Circuits | 83 | 83 | 100.0% |
| EC462 Mixed Signal Circuit Design | 34 | 40 | 85.0% |
| EC463 Speech And Audio Signal Processing | 4 | 4 | 100.0% |
| EC467 Pattern Recognition | 12 | 12 | 100.0% |
| EC468 Secure Communication | 76 | 75 | 101.3% |
| EC469 Opto Electronic Devices | 107 | 118 | 90.7% |
| EC482 Biomedical Engineering | 150 | 180 | 83.3% |
| ECT201 Solid State Devices | 310 | 302 | 102.6% |
| ECT202 Analog Circuits | 214 | 224 | 95.5% |
| ECT203 Logic Circuit Design | 276 | 274 | 100.7% |
| ECT204 Signals And Systems | 213 | 218 | 97.7% |
| ECT205 Network Theory | 278 | 272 | 102.2% |
| ECT206 Computer Architecture And Microcontrollers | 194 | 222 | 87.4% |
| ECT281 Electronic Circuits | 21 | 30 | 70.0% |
| ECT282 Microcontrollers | 6 | 30 | 20.0% |
| ECT283 Analog Communication | 12 | 11 | 109.1% |
| ECT284 Digital Communication | 22 | 25 | 88.0% |
| ECT292 Nanoelectronics | 69 | 74 | 93.2% |
| ECT294 Stochastic Processes For Communication | 9 | 11 | 81.8% |
| ECT301 Linear Integrated Circuits | 188 | 186 | 101.1% |
| ECT302 Electromagnetics | 156 | 157 | 99.4% |
| ECT303 Digital Signal Processing | 202 | 216 | 93.5% |
| ECT304 Vlsi Circuit Design | 155 | 154 | 100.6% |
| ECT305 Analog And Digital Communication | 284 | 286 | 99.3% |
| ECT306 Information Theory And Coding | 194 | 181 | 107.2% |
| ECT307 Control Systems | 116 | 115 | 100.9% |
| ECT312 Digital System Design | 46 | 43 | 107.0% |
| ECT322 Power Electronics | 128 | 126 | 101.6% |
| ECT342 Embedded Systems | 10 | 10 | 100.0% |
| ECT352 Digital Image Processing | 163 | 170 | 95.9% |
| ECT393 Fpga Based System Design | 24 | 27 | 88.9% |
| ECT401 Microwaves And Antennas | 177 | 174 | 101.7% |
| ECT402 Wireless Communicaton | 101 | 101 | 100.0% |
| ECT413 Optical Fiber Communication | 80 | 77 | 103.9% |
| ECT414 Biomedical Engineering | 72 | 72 | 100.0% |
| ECT423 Computer Networks | 22 | 23 | 95.7% |
| ECT434 Secure Communication | 33 | 33 | 100.0% |
| ECT443 Instrumentation | 80 | 78 | 102.6% |
| ECT456 Speech And Audio Processing | 86 | 95 | 90.5% |
| ECT458 Internet Of Things | 23 | 22 | 104.5% |
| ECT468 Renewable Energy Systems | 121 | 128 | 94.5% |
| EE100 Ee 100 Basics Of Electrical Engineering | 240 | 426 | 56.3% |
| EE201 Circuits And Networks | 106 | 103 | 102.9% |
| EE202 Synchronous And Induction Machines | 100 | 99 | 101.0% |
| EE203 Analog Electronic Circuits | 185 | 191 | 96.9% |
| EE204 Digital Electronics And Logic Design | 99 | 95 | 104.2% |
| EE205 Dc Machines And Transformers | 152 | 152 | 100.0% |
| EE206 Material Science | 122 | 114 | 107.0% |
| EE207 Computer Programming | 194 | 206 | 94.2% |
| EE208 Measurements And Instrumentation | 111 | 108 | 102.8% |
| EE209 Electrical Technology | 156 | 178 | 87.6% |
| EE301 Power Generation | 188 | 186 | 101.1% |
| EE302 Electromagnetics | 141 | 135 | 104.4% |
| EE303 Linear Control Systems | 126 | 123 | 102.4% |
| EE304 Advanced Control Theory | 91 | 90 | 101.1% |
| EE305 Power Electronics | 212 | 208 | 101.9% |
| EE306 Power System Analysis | 128 | 124 | 103.2% |
| EE307 Signal And Systems | 147 | 144 | 102.1% |
| EE308 Electric Drives | 177 | 174 | 101.7% |
| EE309 Microprocessor And Embedded Systems | 148 | 145 | 102.1% |
| EE311 Electrical Drives & Control For Automation | 404 | 436 | 92.7% |
| EE352 Comprehensive Exam | 96 | 96 | 100.0% |
| EE365 Digital System Design | 39 | 36 | 108.3% |
| EE366 Illumination Technology | 127 | 125 | 101.6% |
| EE367 New And Renewable Sources Of Energy | 132 | 131 | 100.8% |
| EE369 High Voltage Engineering | 95 | 96 | 99.0% |
| EE372 Biomedical Instrumentation | 200 | 196 | 102.0% |
| EE401 Electronic Communication | 215 | 211 | 101.9% |
| EE402 Special Electrical Machines | 119 | 116 | 102.6% |
| EE403 Distributed Generation And Smart Grids | 120 | 118 | 101.7% |
| EE404 Industrial Instrumentation And Automation | 133 | 161 | 82.6% |
| EE405 Electrical System Design | 143 | 145 | 98.6% |
| EE407 Digital Signal Processing | 151 | 149 | 101.3% |
| EE409 Electrical Machine Design | 149 | 142 | 104.9% |
| EE465 Power Quality | 144 | 137 | 105.1% |
| EE469 Electric And Hybrid Vehicles | 146 | 143 | 102.1% |
| EE474 Energy Management And Auditing | 89 | 82 | 108.5% |
| EET201 Circuits And Networks | 184 | 183 | 100.5% |
| EET202 Dc Machines And Transformers | 200 | 199 | 100.5% |
| EET203 Measurements And Instrumentation | 148 | 150 | 98.7% |
| EET204 Electromagnetic Theory | 184 | 180 | 102.2% |
| EET205 Analog Electronics | 160 | 186 | 86.0% |
| EET206 Digital Electronics | 160 | 179 | 89.4% |
| EET283 Introduction To Power Engineering | 34 | 38 | 89.5% |
| EET284 Energy Systems | 49 | 48 | 102.1% |
| EET292 Network Analysis And Synthesis | 24 | 75 | 32.0% |
| EET301 Power Systems I | 185 | 183 | 101.1% |
| EET302 Linear Control Systems | 133 | 133 | 100.0% |
| EET303 Microprocessors And Microcontrollers | 184 | 189 | 97.4% |
| EET304 Power Systems Ii | 147 | 151 | 97.4% |
| EET305 Signals And Systems | 153 | 153 | 100.0% |
| EET306 Power Electronics | 150 | 149 | 100.7% |
| EET307 Synchronous And Induction Machine | 141 | 153 | 92.2% |
| EET312 Biomedical Instrumentation | 138 | 132 | 104.5% |
| EET322 Renewable Energy Systems | 83 | 83 | 100.0% |
| EET352 Object Oriented Programming | 13 | 12 | 108.3% |
| EET396 Analysis Of Power Electronic Circuits | 22 | 22 | 100.0% |
| EET401 Advanced Control Systems | 193 | 195 | 99.0% |
| EET402 Electrical System Design And Estimation | 96 | 96 | 100.0% |
| EET413 Electric Drives | 84 | 92 | 91.3% |
| EET418 Electric And Hybrid Vehicles | 64 | 61 | 104.9% |
| EET418042502 Electric And Hybrid Vehicles | 23 | 30 | 76.7% |
| EET424 Energy Management | 109 | 107 | 101.9% |
| EET425 Energy Management | 24 | 24 | 100.0% |
| EET426 Special Electric Machines | 85 | 84 | 101.2% |
| EET463 Illumination Technology | 133 | 145 | 91.7% |
| EST100 Engineering Mechanics | 700 | 715 | 97.9% |
| EST102 Programming In C | 320 | 380 | 84.2% |
| EST103 Basics Of Electrical And Electronics Engineering | 14 | 15 | 93.3% |
| EST120 Basics Of Civil & Mechanical Engineering | 936 | 936 | 100.0% |
| EST130 Basics Of Electrical & Electronics Engineering | 720 | 710 | 101.4% |
| EST200 Design & Engineering | 1967 | 2058 | 95.6% |
| GAEST305 Digital Electronics And Logic Design | 13 | 28 | 46.4% |
| GAMAT101 Mathematics For Information Science-I | 30 | 30 | 100.0% |
| GAMAT201 Mathematics For Information Science -2 | 4 | 6 | 66.7% |
| GAMAT301 Mathematics For Information Science-3 | 9 | 9 | 100.0% |
| GAPHT121 Physics For Information Science | 60 | 62 | 96.8% |
| GBEST213 Engineering Mechanics | 11 | 11 | 100.0% |
| GBPHT121 Physics For Electrical Science | 7 | 7 | 100.0% |
| GCCYT122 Chemistry For Physicsl Science | 24 | 24 | 100.0% |
| GCEST103 Engineering Mechanics | 19 | 26 | 73.1% |
| GNEST305 Introduction To Artificial Intelligence And Data Science | 47 | 47 | 100.0% |
| GXCYT122 Chemistry For Information Science And Electrical Science | 60 | 60 | 100.0% |
| GXEST203 Foundation Of Computing From Hardware Essentials To Web Design | 16 | 24 | 66.7% |
| GXEST204 Programming In C | 19 | 19 | 100.0% |
| GYMAT101 Mathematics For Electrical Science And Physical Science-I | 22 | 22 | 100.0% |
| GYMAT201 Mathematics For Electrical Science And Physical Science-2 | 11 | 24 | 45.8% |
| GYMAT301 Mathematics For Electrical Science And Physical Science-3 | 7 | 6 | 116.7% |
| GZPHT121 Physics For Physical Science And Life Science | 9 | 9 | 100.0% |
| HS200 Business Economics | 1555 | 1440 | 108.0% |
| HS210 Life Skills | 240 | 240 | 100.0% |
| HS300 Principles Of Management | 918 | 900 | 102.0% |
| HUN101 Life Skills | 203 | 203 | 100.0% |
| HUN102 Professional Communication | 66 | 96 | 68.8% |
| HUT200 Professional Ethics | 1491 | 1400 | 106.5% |
| HUT300 Industrial Economics & Foreign Trade | 1392 | 1352 | 103.0% |
| HUT310 Management For Engineers | 843 | 810 | 104.1% |
| IC302 Control Engineering - Ii | 13 | 13 | 100.0% |
| IC304 Discrete Time Signsl Processing | 5 | 5 | 100.0% |
| IC306 Industrial Instrumentation-Ii | 8 | 23 | 34.8% |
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
| IE306 Supply Chain And Logistics Management | 52 | 66 | 78.8% |
| ITT202 Principles Of Object Oriented Techniques | 26 | 26 | 100.0% |
| ITT203 Digital System Design | 21 | 22 | 95.5% |
| ITT204 Computer Organization | 24 | 28 | 85.7% |
| ITT206 Database Management Systems | 16 | 17 | 94.1% |
| MA101 Calculus | 36 | 36 | 100.0% |
| MA102 Differential Equations | 264 | 414 | 63.8% |
| MA201 Linear Algebra And Complex Analysis | 588 | 564 | 104.3% |
| MA202 Probability Distributions | 1183 | 1141 | 103.7% |
| MA204 Probability | 644 | 644 | 100.0% |
| MA205 Probability | 13 | 13 | 100.0% |
| MAT101 Linear Algebra And Calculus | 792 | 784 | 101.0% |
| MAT102 Vectorcalculus , Differential Equations And Transforms | 305 | 305 | 100.0% |
| MAT201 Partial Differential Equations And Complex Analysis | 420 | 476 | 88.2% |
| MAT202 Probability | 495 | 480 | 103.1% |
| MAT203 Discrete Mathematical Structures | 344 | 328 | 104.9% |
| MAT204 Probability | 728 | 712 | 102.2% |
| MAT206 Graph Theory | 704 | 776 | 90.7% |
| MAT208 Probability | 13 | 17 | 76.5% |
| MAT236 Mathematics For Artificial Intelligence | 138 | 137 | 100.7% |
| MAT256 Probability And Statistical Modelling | 410 | 364 | 112.6% |
| MAT266 Mathematical Foundations For Security Systems | 3 | 3 | 100.0% |
| MAT382 Algebra And Number Theory | 10 | 11 | 90.9% |
| MCN201 Sustainable Engineering | 572 | 528 | 108.3% |
| MCN202 Constitution Of India | 564 | 552 | 102.2% |
| MCN301 Disaster Management | 412 | 416 | 99.0% |
| MCN401 Industrial Safety Engineering | 158 | 162 | 97.5% |
| ME100 Basics Of Mechanical Engineering | 0 | 228 | 0.0% |
| ME200 Fluid Mechanics And Machinery | 282 | 266 | 106.0% |
| ME201 Mechanics Of Solids(Me | 123 | 127 | 96.9% |
| ME202 Advanced Mechanics Of Solids | 115 | 107 | 107.5% |
| ME203 Mechanics Of Fluids | 135 | 131 | 103.1% |
| ME204 Thermal Engineering | 134 | 141 | 95.0% |
| ME205 Thermodynamics | 152 | 158 | 96.2% |
| ME206 Fluid Machinery(Me) | 161 | 150 | 107.3% |
| ME210 Metallurgy And Materials Engineering | 356 | 346 | 102.9% |
| ME211 Mechanics Of Solids And Mechanics Of Machines | 8 | 7 | 114.3% |
| ME220 Manufacturing Technology | 330 | 320 | 103.1% |
| ME301 Mechanics Of Machinery | 228 | 226 | 100.9% |
| ME302 Heat And Mass Transfer | 99 | 113 | 87.6% |
| ME303 Machine Tools And Signal Manufacturing | 142 | 142 | 100.0% |
| ME304 Dynamics Of Machinery | 136 | 132 | 103.0% |
| ME305 Computer Programming & Numerical Methods | 97 | 117 | 82.9% |
| ME306 Advanced Manufacturing Technology | 56 | 69 | 81.2% |
| ME308 Computer Aided Design And Analysis | 162 | 154 | 105.2% |
| ME312 Metrology And Instrumentation | 147 | 145 | 101.4% |
| ME352 Comprehensive Exam | 80 | 120 | 66.7% |
| ME366 Advanced Metal Joining Technology | 72 | 72 | 100.0% |
| ME367 Non-Destructive Testing | 108 | 105 | 102.9% |
| ME368 Me 368 Marketing Management | 31 | 31 | 100.0% |
| ME369 Tribology | 77 | 124 | 62.1% |
| ME372 Me 372 Operations Research | 0 | 29 | 0.0% |
| ME376 Maintenance Engineering | 60 | 60 | 100.0% |
| ME401 Design Of Machine Elements-I | 139 | 138 | 100.7% |
| ME402 Design Of Machine Elements-Ii | 76 | 93 | 81.7% |
| ME403 Advanced Energy Engineering | 59 | 59 | 100.0% |
| ME404 Industrial Engineering | 126 | 123 | 102.4% |
| ME405 Refrigeration And Air Conditioning | 228 | 221 | 103.2% |
| ME407 Mechatronics | 80 | 107 | 74.8% |
| ME409 Compressible Fluid Flow | 149 | 146 | 102.1% |
| ME462 Propulsion Engineering | 9 | 9 | 100.0% |
| ME463 Automobile Engineering | 133 | 132 | 100.8% |
| ME467 Cryogenic Engineering | 9 | 9 | 100.0% |
| ME476 Material Handling & Facilities Planning | 101 | 93 | 108.6% |
| MET201 Mechanics Of Solids | 168 | 162 | 103.7% |
| MET202 Engineering Thermodynamics | 188 | 186 | 101.1% |
| MET203 Mechanics Of Fluids | 121 | 121 | 100.0% |
| MET204 Manufacturing Process | 196 | 213 | 92.0% |
| MET205 Metallurgy And Material Science | 184 | 176 | 104.5% |
| MET206 Fluid Machinery | 167 | 183 | 91.3% |
| MET285 Material Science And Technology (Minor) | 7 | 7 | 100.0% |
| MET296 Materials In Manufacturing | 49 | 47 | 104.3% |
| MET301 Mechanics Of Machinery | 159 | 153 | 103.9% |
| MET302 Heat And Mass Transfer | 118 | 117 | 100.9% |
| MET303 Thermal Engineering | 194 | 194 | 100.0% |
| MET304 Dynamics And Design Of Machinery | 128 | 150 | 85.3% |
| MET305 Industrial & Systems Engineering | 153 | 150 | 102.0% |
| MET306 Advanced Manufacturing Engineering | 164 | 185 | 88.6% |
| MET307 Machine Tools And Metrology | 147 | 174 | 84.5% |
| MET312 Non Destructive Testing | 139 | 135 | 103.0% |
| MET352 Automobile Engineering | 70 | 70 | 100.0% |
| MET372 Advanced Metal Joining Techniques | 167 | 163 | 102.5% |
| MET397 Fluid Power Automation | 33 | 38 | 86.8% |
| MET398 Advanced Numerical Controlled Machining | 20 | 20 | 100.0% |
| MET401 Design Of Machine Elements | 105 | 117 | 89.7% |
| MET402 Mechatronics | 126 | 123 | 102.4% |
| MET413 Advanced Methods In Nondestructive Testing | 147 | 159 | 92.5% |
| MET414 Quality Management | 87 | 97 | 89.7% |
| MET416 Composite Materials | 42 | 42 | 100.0% |
| MET445 Renewable Energy Engineering | 162 | 159 | 101.9% |
| MET458 Advanced Energy Engineering | 49 | 58 | 84.5% |
| MET463 Operations Management | 159 | 157 | 101.3% |
| MET464 Micro And Nano Manufacturing | 51 | 64 | 79.7% |
| MET466 Technology Management | 70 | 69 | 101.4% |
| MET468 Additive Manufacturing | 48 | 46 | 104.3% |
| MET478 Power Plant Engineering | 46 | 45 | 102.2% |
| MP469 Industrial Psychology And Organizational Behaviour | 390 | 384 | 101.6% |
| MR201 C Programming | 81 | 72 | 112.5% |
| MR202 Sensors And Actuators(Mc) | 89 | 81 | 109.9% |
| MR205 Science Of Measurement | 120 | 125 | 96.0% |
| MR301 Linear Control Systems | 64 | 67 | 95.5% |
| MR302 Robotics Engineering | 18 | 17 | 105.9% |
| MR303 Microprocessor And Microcontrollers | 77 | 79 | 97.5% |
| MR304 Digital Image Processing And Machine Vision | 50 | 44 | 113.6% |
| MR305 Plc And Data Acquisition Systems | 84 | 68 | 123.5% |
| MR306 Mechanics Of Solids | 42 | 41 | 102.4% |
| MR307 Thermodynamics | 83 | 74 | 112.2% |
| MR308 Digital Manufacturing | 18 | 16 | 112.5% |
| MR352 Comprehensive Exam | 14 | 14 | 100.0% |
| MR362 Digital Signal Processing | 8 | 8 | 100.0% |
| MR363 Object Oriented Programming | 109 | 102 | 106.9% |
| MR364 Energy Engineering And Management | 20 | 20 | 100.0% |
| MR401 Advanced Automation Systems | 71 | 75 | 94.7% |
| MR402 Soft Computing Techniques | 69 | 67 | 103.0% |
| MR403 Nanotechnology | 96 | 91 | 105.5% |
| MR404 Power Electronics And Drives | 52 | 47 | 110.6% |
| MR405 Embedded Systems | 61 | 59 | 103.4% |
| MR407 Autotronics | 31 | 29 | 106.9% |
| MR409 Micro Electro Mechanical Systems | 48 | 39 | 123.1% |
| MR463 Bio Mechatronics | 10 | 10 | 100.0% |
| MR465 Entrepreneurship | 60 | 67 | 89.6% |
| MR468 Research Methodology | 36 | 34 | 105.9% |
| MR469 Industrial Psychology And Organisational Behaviour | 20 | 23 | 87.0% |
| MRT201 Electrical Machines & Drives | 162 | 172 | 94.2% |
| MRT202 Thermodynamics | 177 | 182 | 97.3% |
| MRT203 Analog And Digital Electronics | 142 | 136 | 104.4% |
| MRT204 Sensors And Actuators | 177 | 170 | 104.1% |
| MRT205 Mechanics Of Solids | 188 | 189 | 99.5% |
| MRT206 Microprocessor And Embedded Systems | 194 | 210 | 92.4% |
| MRT281 Introduction To Sensors And Actuators | 40 | 55 | 72.7% |
| MRT282 Fundamentals Of Analog And Digital Electronics | 41 | 46 | 89.1% |
| MRT292 Micro Mechatronic Systems | 20 | 21 | 95.2% |
| MRT294 Industrial Automation | 28 | 28 | 100.0% |
| MRT301 Introduction To Robotics | 26 | 25 | 104.0% |
| MRT302 Robotics & Automation | 106 | 98 | 108.2% |
| MRT303 Linear Control Systems | 183 | 187 | 97.9% |
| MRT304 Digital Image Processing & Machine Vision | 118 | 123 | 95.9% |
| MRT305 Plc & Data Acquisition Systems | 157 | 147 | 106.8% |
| MRT306 Industrial Hydraulics & Pneumatics | 155 | 165 | 93.9% |
| MRT307 Soft Computing Techniques | 116 | 116 | 100.0% |
| MRT312 Object Oriented Programming | 1 | 20 | 5.0% |
| MRT322 Biomedical Instrumentation | 95 | 95 | 100.0% |
| MRT342 Automobile Engineering | 55 | 54 | 101.9% |
| MRT393 Drives And Control System For Automation | 26 | 28 | 92.9% |
| MRT395 Advanced Control Systems | 24 | 35 | 68.6% |
| MRT396 Advanced Computer Concept For Automation | 1 | 10 | 10.0% |
| MRT401 Advanced Automation Systems | 112 | 115 | 97.4% |
| MRT402 Autotronics | 70 | 71 | 98.6% |
| MRT414 Iot And Applications | 7 | 20 | 35.0% |
| MRT428 Bio Mechatronics | 37 | 38 | 97.4% |
| MRT433 Renewable Energy | 110 | 127 | 86.6% |
| MRT434 Special Electrical Machines And Application | 43 | 43 | 100.0% |
| MRT453 Entrepreneurship | 26 | 23 | 113.0% |
| MRT456 Ergonomics | 35 | 40 | 87.5% |
| PBADT304 Introduction To Data Science | 9 | 9 | 100.0% |
| PBCCT304 Basic Concepts In Computer Networks | 10 | 9 | 111.1% |
| PBCET304 Surveying & Geomatics | 36 | 34 | 105.9% |
| PBCST304 Object Oriented Programming | 13 | 27 | 48.1% |
| PBECT304 Logic Circuit Design | 17 | 17 | 100.0% |
| PBEET304 Analog Electronics | 24 | 31 | 77.4% |
| PBMET304 Manufacturing Processes | 23 | 23 | 100.0% |
| PCAIT302 Foundations Of Artificial Intelligence | 35 | 35 | 100.0% |
| PCCET205 Mechanics Of Solids | 20 | 20 | 100.0% |
| PCCET302 Fluid Mechanics | 32 | 33 | 97.0% |
| PCCET303 Structural Analysis-1 | 25 | 24 | 104.2% |
| PCCST205 Discrete Mathematics | 23 | 24 | 95.8% |
| PCCST302 Theory Of Computation | 11 | 10 | 110.0% |
| PCCST303 Data Structures And Algorithms | 15 | 14 | 107.1% |
| PCECT205 Network Theory | 22 | 22 | 100.0% |
| PCECT302 Solid State Devices | 30 | 28 | 107.1% |
| PCECT303 Analog Circuits | 48 | 48 | 100.0% |
| PCEET205 Measurements And Instrumentation | 21 | 21 | 100.0% |
| PCEET302 Circuits & Networks | 48 | 48 | 100.0% |
| PCEET303 Dc Machines & Transformers | 37 | 37 | 100.0% |
| PCMET205 Material Science And Engineering | 21 | 22 | 95.5% |
| PCMRT205 Transducers & Measurements | 8 | 8 | 100.0% |
| PCMRT302 Electrical Machines & Drives | 8 | 8 | 100.0% |
| PCMRT303 Mechanics Of Solids | 10 | 10 | 100.0% |
| PH100 Engineering Physics | 30 | 210 | 14.3% |
| PHT100 Engineering Physics A | 1104 | 1098 | 100.5% |
| PHT110 Engineering Physics B | 237 | 285 | 83.2% |
| RAT201 Processing And Properties Of Materials | 145 | 133 | 109.0% |
| RAT202 Kinematics And Dynamics Of Mechanisms | 106 | 104 | 101.9% |
| RAT203 Electronic Devices And Circuits | 113 | 111 | 101.8% |
| RAT204 Manufacturing Processes | 87 | 104 | 83.7% |
| RAT205 Digital Electronics | 145 | 141 | 102.8% |
| RAT206 Microcontrollers And Embedded Systems | 177 | 173 | 102.3% |
| RAT281 Basics Of Robotics | 93 | 100 | 93.0% |
| RAT282 Introduction To Industrial Automation | 40 | 53 | 75.5% |
| RAT292 Sensors And Actuators For Robots | 18 | 16 | 112.5% |
| RAT301 Introduction To Robotics | 136 | 135 | 100.7% |
| RAT302 Design Of Machine Elements | 82 | 82 | 100.0% |
| RAT303 Solid Mechanics | 146 | 147 | 99.3% |
| RAT304 Electric Drives And Control | 74 | 72 | 102.8% |
| RAT305 Industrial Automation | 97 | 100 | 97.0% |
| RAT306 Signals And Systems | 111 | 115 | 96.5% |
| RAT307 Control Systems | 101 | 102 | 99.0% |
| RAT312 Sensors And Transducers | 73 | 69 | 105.8% |
| RAT342 Mechanical Measurements And Metrology | 76 | 74 | 102.7% |
| RAT393 Plc And Scada | 11 | 12 | 91.7% |
| RAT401 Algorithms And Data Structures | 122 | 120 | 101.7% |
| RAT402 Ai And Machine Learning | 25 | 23 | 108.7% |
| RAT416 Design Of Manufacturing And Assembly | 0 | 30 | 0.0% |
| RAT418 Mechatronic System Design | 35 | 34 | 102.9% |
| RAT423 Plc And Distributed Control Systems | 29 | 29 | 100.0% |
| RAT433 Theory Of Elasticity | 26 | 28 | 92.9% |
| RAT454 Cnc Machines | 18 | 23 | 78.3% |
| RAT473 Fundamentals Of Momentum | 19 | 19 | 100.0% |
| UCEST105 Algorithmic Thinking With Python | 29 | 29 | 100.0% |
| UCEST206 Engineering Entrepreneurship & Ipr | 5 | 5 | 100.0% |
| UCHUT346 Economics For Engineers | 6 | 22 | 27.3% |
| UCHUT347 Engineering Ethics And Sustainable Development | 32 | 33 | 97.0% |

## Paper coverage

| Paper | Answered | Eligible | Coverage |
|---|---|---|---|
| 221ECE050 · February 2023 (Regular) | 0 | 4 | 0.0% |
| 221ECE050 · January 2024 (Regular) | 0 | 6 | 0.0% |
| 221ECE056 · December 2023 (Regular) | 0 | 9 | 0.0% |
| 221ECE056 · February 2023 (Regular) | 0 | 5 | 0.0% |
| 221ECS002 · December 2023 (Regular) | 1 | 4 | 25.0% |
| 221ECS002 · March 2023 (Regular) | 1 | 7 | 14.3% |
| 221ECS006 · January 2024 (Regular) | 0 | 8 | 0.0% |
| 221ECS006 · March 2023 (Regular) | 5 | 6 | 83.3% |
| 221EME036 · December 2023 (Regular) | 0 | 8 | 0.0% |
| 221EME036 · March 2023 (Regular) | 1 | 5 | 20.0% |
| 221EME042 · December 2023 (Regular) | 11 | 12 | 91.7% |
| 221EME043 · February 2023 (Regular) | 7 | 7 | 100.0% |
| 221EME044 · February 2023 (Regular) | 2 | 4 | 50.0% |
| 221TCE004 · May 2025 (Regular) | 0 | 5 | 0.0% |
| 221TCE009 · December 2022 (Regular) | 8 | 8 | 100.0% |
| 221TCE009 · December 2023 (Regular) | 10 | 13 | 76.9% |
| 221TCE010 · August 2025 (Regular) | 0 | 5 | 0.0% |
| 221TCE010 · December 2022 (Regular) | 0 | 6 | 0.0% |
| 221TCE010 · December 2023 (Regular) | 0 | 1 | 0.0% |
| 221TCE100 · August 2025 (Regular) | 18 | 17 | 105.9% |
| 221TCE100 · December 2022 (Regular) | 8 | 12 | 66.7% |
| 221TCE100 · December 2023 (Regular) | 8 | 8 | 100.0% |
| 221TCS001 · December 2022 (Regular) | 8 | 14 | 57.1% |
| 221TCS001 · December 2023 (Regular) | 13 | 16 | 81.2% |
| 221TCS002 · December 2022 (Regular) | 14 | 14 | 100.0% |
| 221TCS002 · December 2023 (Regular) | 7 | 7 | 100.0% |
| 221TCS100 · December 2022 (Regular) | 6 | 13 | 46.2% |
| 221TCS100 · December 2023 (Regular) | 7 | 8 | 87.5% |
| 221TME007 · December 2023 (Regular) | 5 | 6 | 83.3% |
| 221TME007 · Decembet 2022 (Regular) | 6 | 10 | 60.0% |
| 221TME008 · December 2022 (Regular) | 8 | 12 | 66.7% |
| 221TME008 · December 2024 (Regular) | 9 | 12 | 75.0% |
| 221TME100 · December 2022 (Regular) | 9 | 11 | 81.8% |
| 221TME100 · December 2023 (Regular) | 15 | 14 | 107.1% |
| ADT301 · December 2022 (Regular) | 18 | 29 | 62.1% |
| ADT301 · December 2023 (Regular) | 21 | 20 | 105.0% |
| ADT301 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| ADT301 · June 2026 (Supplementary) | 30 | 27 | 111.1% |
| ADT301 · May 2025 (Supplementary) | 30 | 27 | 111.1% |
| ADT301 · November 2024 (Regular) | 25 | 24 | 104.2% |
| ADT302 · December 2025 (Supplementary) | 30 | 28 | 107.1% |
| ADT302 · June 2023 (Regular) | 17 | 16 | 106.2% |
| ADT302 · May 2024 (Regular) | 23 | 23 | 100.0% |
| ADT402 · August 2024 (Supplementary) | 30 | 29 | 103.4% |
| ADT402 · May 2024 (Regular) | 10 | 28 | 35.7% |
| ADT402 · September 2026 (Supplementary) | 23 | 23 | 100.0% |
| ADT453 · April 2025 (Supplementary) | 28 | 28 | 100.0% |
| ADT453 · December 2023 (Regular) | 23 | 22 | 104.5% |
| ADT453 · November 2024 (Regular) | 20 | 21 | 95.2% |
| AE306 · July 2021 (Regular) | 14 | 14 | 100.0% |
| AET206 · July 2021 (Regular) | 0 | 32 | 0.0% |
| AIT304 · December 2025 (Supplementary) | 30 | 30 | 100.0% |
| AIT304 · January 2024 (Supplementary) | 29 | 30 | 96.7% |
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
| AIT362 · April 2025 (Regular) | 21 | 29 | 72.4% |
| AIT362 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| AIT362 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| AIT362 · June 2023 (Regular) | 27 | 27 | 100.0% |
| AIT401 · April 2025 (Supplementary) | 28 | 27 | 103.7% |
| AIT401 · December 2023 (Regular) | 26 | 25 | 104.0% |
| AIT401 · May 2026 (Supplementary) | 24 | 23 | 104.3% |
| AIT401 · November 2024 (Regular) | 23 | 23 | 100.0% |
| AIT426 · April 2025 (Regular) | 16 | 16 | 100.0% |
| AIT426 · April 2026 (Regular) | 16 | 16 | 100.0% |
| AMT305 · December 2022 (Regular) | 46 | 46 | 100.0% |
| AMT305 · December 2023 (Regular) | 38 | 38 | 100.0% |
| AMT305 · June 2024 (Supplementary) | 56 | 52 | 107.7% |
| AMT305 · June 2026 (Supplementary) | 48 | 46 | 104.3% |
| AMT305 · May 2025 (Regular) | 58 | 56 | 103.6% |
| AMT305 · November 2024 (Regular) | 50 | 54 | 92.6% |
| AMT305 · November 2025 (Regular) | 22 | 22 | 100.0% |
| AMT416 · May 2024 (Regular) | 23 | 23 | 100.0% |
| AMT416 · September 2026 (Supplementary) | 25 | 25 | 100.0% |
| AO401 · December 2021 (Regular) | 19 | 18 | 105.6% |
| AO403 · December 2021 (Regular) | 2 | 2 | 100.0% |
| AO405 · December 2021 (Regular) | 21 | 25 | 84.0% |
| BE100 · April 2018 (Regular) | 66 | 66 | 100.0% |
| BE100 · December 2018 (Regular) | 54 | 54 | 100.0% |
| BE100 · May 2019 (Regular) | 90 | 90 | 100.0% |
| BE101 · December 2017 (Regular) | 168 | 180 | 93.3% |
| BE101 · December 2018 (Regular) | 132 | 126 | 104.8% |
| BE102 · April 2018 (Regular) | 48 | 48 | 100.0% |
| BE102 · May 2019 (Regular) | 84 | 78 | 107.7% |
| BE103 · December 2018 (Regular) | 114 | 114 | 100.0% |
| BE103 · January 2016 (Regular) | 222 | 216 | 102.8% |
| BE110 · April 2018 (Regular) | 18 | 48 | 37.5% |
| BE110 · December 2017 (Regular) | 18 | 48 | 37.5% |
| BE110 · December 2018 (Regular) | 36 | 36 | 100.0% |
| BE110 · May 2019 (Regular) | 30 | 30 | 100.0% |
| BM362 · June 2020 (Regular) | 4 | 4 | 100.0% |
| BT362 · June 2022 (Regular) | 36 | 36 | 100.0% |
| BT362 · June 2023 (Supplementary) | 12 | 12 | 100.0% |
| BT362 · May 2019 (Regular) | 90 | 90 | 100.0% |
| BT362 · May 2023 (Supplementary) | 54 | 108 | 50.0% |
| BT362 · May 2024 (Supplementary) | 60 | 150 | 40.0% |
| BT362 · October 2019 (Supplementary) | 132 | 132 | 100.0% |
| BT362 · October 2022 (Supplementary) | 150 | 132 | 113.6% |
| CCT292 · May 2025 (Regular) | 10 | 28 | 35.7% |
| CCT304 · April 2026 (Regular) | 21 | 21 | 100.0% |
| CCT305 · June 2026 (Supplementary) | 23 | 22 | 104.5% |
| CCT305 · November 2025 (Regular) | 25 | 24 | 104.2% |
| CCT307 · June 2026 (Supplementary) | 27 | 27 | 100.0% |
| CCT352 · April 2026 (Regular) | 1 | 18 | 5.6% |
| CCT394 · April 2026 (Regular) | 1 | 16 | 6.2% |
| CE100 · April 2018 (Regular) | 108 | 156 | 69.2% |
| CE100 · December 2017 (Regular) | 54 | 54 | 100.0% |
| CE100 · December 2018 (Regular) | 72 | 72 | 100.0% |
| CE100 · May 2019 (Regular) | 84 | 156 | 53.8% |
| CE201 · April 2018 (Supplementary) | 14 | 14 | 100.0% |
| CE201 · December 2017 (Regular) | 12 | 12 | 100.0% |
| CE201 · December 2018 (Regular) | 22 | 23 | 95.7% |
| CE201 · December 2019 (Regular) | 18 | 18 | 100.0% |
| CE201 · December 2020 (Supplementary) | 13 | 12 | 108.3% |
| CE201 · December 2022 (Supplementary) | 17 | 17 | 100.0% |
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
| CE202 · May 2023 (Supplementary) | 15 | 15 | 100.0% |
| CE202 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| CE203 · April 2018 (Supplementary) | 19 | 19 | 100.0% |
| CE203 · December 2017 (Regular) | 15 | 19 | 78.9% |
| CE203 · December 2018 (Regular) | 10 | 10 | 100.0% |
| CE203 · December 2019 (Regular) | 24 | 24 | 100.0% |
| CE203 · December 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE203 · December 2022 (Supplementary) | 24 | 24 | 100.0% |
| CE203 · December 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE203 · January 2022 (Supplementary) | 19 | 19 | 100.0% |
| CE203 · June 2024 (Supplementary) | 20 | 20 | 100.0% |
| CE203 · May 2019 (Supplementary) | 24 | 23 | 104.3% |
| CE203 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CE204 · April 2018 (Regular) | 20 | 20 | 100.0% |
| CE204 · August 2021 (Supplementary) | 22 | 21 | 104.8% |
| CE204 · December 2018 (Supplementary) | 10 | 10 | 100.0% |
| CE204 · December 2019 (Supplementary) | 18 | 18 | 100.0% |
| CE204 · June 2022 (Supplementary) | 18 | 18 | 100.0% |
| CE204 · September 2020 (Supplementary) | 2 | 2 | 100.0% |
| CE205 · April 2018 (Supplementary) | 18 | 20 | 90.0% |
| CE205 · December 2017 (Regular) | 19 | 18 | 105.6% |
| CE205 · December 2018 (Regular) | 2 | 2 | 100.0% |
| CE205 · December 2019 (Regular) | 9 | 9 | 100.0% |
| CE205 · December 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE205 · December 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE205 · December 2023 (Supplementary) | 18 | 17 | 105.9% |
| CE205 · January 2022 (Supplementary) | 21 | 20 | 105.0% |
| CE205 · June 2024 (Supplementary) | 3 | 3 | 100.0% |
| CE205 · May 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE205 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| CE206 · April 2018 (Regular) | 16 | 24 | 66.7% |
| CE206 · August 2021 (Supplementary) | 25 | 24 | 104.2% |
| CE206 · December 2018 (Supplementary) | 15 | 15 | 100.0% |
| CE206 · December 2019 (Supplementary) | 7 | 7 | 100.0% |
| CE206 · January 2024 (Supplementary) | 25 | 24 | 104.2% |
| CE206 · June 2022 (Supplementary) | 20 | 19 | 105.3% |
| CE206 · May 2019 (Regular) | 10 | 21 | 47.6% |
| CE206 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| CE206 · September 2020 (Supplementary) | 25 | 24 | 104.2% |
| CE207 · April 2018 (Supplementary) | 19 | 19 | 100.0% |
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
| CE208 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| CE208 · Lune 2022 (Supplementary) | 15 | 15 | 100.0% |
| CE208 · May 2019 (Regular) | 16 | 16 | 100.0% |
| CE208 · May 2023 (Supplementary) | 26 | 23 | 113.0% |
| CE208 · September 2020 (Supplementary) | 38 | 35 | 108.6% |
| CE301 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| CE301 · December 2017 (Regular) | 13 | 13 | 100.0% |
| CE301 · December 2018 (Regular) | 6 | 6 | 100.0% |
| CE301 · December 2019 (Regular) | 10 | 10 | 100.0% |
| CE301 · December 2023 (Supplementary) | 19 | 19 | 100.0% |
| CE301 · January 2022 (Supplementary) | 17 | 17 | 100.0% |
| CE301 · January 2023 (Supplementary) | 22 | 22 | 100.0% |
| CE301 · June 2024 (Supplementary) | 17 | 17 | 100.0% |
| CE301 · May 2019 (Regular) | 11 | 11 | 100.0% |
| CE301 · September 2020 (Supplementary) | 13 | 13 | 100.0% |
| CE302 · April 2018 (Regular) | 6 | 16 | 37.5% |
| CE302 · December 2019 (Supplementary) | 18 | 17 | 105.9% |
| CE302 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| CE302 · July 2021 (Regular) | 11 | 11 | 100.0% |
| CE302 · May 2019 (Regular) | 12 | 12 | 100.0% |
| CE302 · May 2022 (Supplementary) | 14 | 14 | 100.0% |
| CE302 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE302 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| CE302 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| CE303 · April 2018 (Supplementary) | 22 | 22 | 100.0% |
| CE303 · December 2017 (Regular) | 7 | 7 | 100.0% |
| CE303 · December 2018 (Regular) | 4 | 4 | 100.0% |
| CE303 · December 2019 (Regular) | 7 | 7 | 100.0% |
| CE303 · December 2020 (Regular) | 4 | 4 | 100.0% |
| CE303 · December 2023 (Supplementary) | 9 | 8 | 112.5% |
| CE303 · January 2023 (Supplementary) | 5 | 5 | 100.0% |
| CE303 · June 2024 (Supplementary) | 11 | 13 | 84.6% |
| CE303 · May 2019 (Supplementary) | 7 | 6 | 116.7% |
| CE303 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| CE304 · April 2018 (Regular) | 13 | 13 | 100.0% |
| CE304 · January 2024 (Supplementary) | 14 | 14 | 100.0% |
| CE304 · July 2021 (Regular) | 9 | 9 | 100.0% |
| CE304 · May 2019 (Regular) | 15 | 15 | 100.0% |
| CE304 · May 2022 (Supplementary) | 12 | 12 | 100.0% |
| CE304 · May 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE304 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| CE304 · September 2020 (Supplementary) | 6 | 5 | 120.0% |
| CE305 · April 2018 (Supplementary) | 24 | 24 | 100.0% |
| CE305 · December 2017 (Regular) | 19 | 18 | 105.6% |
| CE305 · December 2018 (Regular) | 20 | 20 | 100.0% |
| CE305 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CE305 · December 2020 (Regular) | 23 | 23 | 100.0% |
| CE305 · December 2023 (Supplementary) | 22 | 22 | 100.0% |
| CE305 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| CE305 · January 2023 (Supplementary) | 23 | 20 | 115.0% |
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
| CE306 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| CE307 · April 2018 (Supplementary) | 11 | 11 | 100.0% |
| CE307 · December 2017 (Regular) | 6 | 6 | 100.0% |
| CE307 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CE307 · December 2019 (Regular) | 15 | 15 | 100.0% |
| CE307 · December 2020 (Regular) | 25 | 24 | 104.2% |
| CE307 · December 2023 (Supplementary) | 26 | 25 | 104.0% |
| CE307 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| CE307 · January 2023 (Supplementary) | 14 | 14 | 100.0% |
| CE307 · June 2024 (Supplementary) | 23 | 24 | 95.8% |
| CE307 · May 2019 (Supplementary) | 20 | 20 | 100.0% |
| CE307 · September 2020 (Supplementary) | 10 | 9 | 111.1% |
| CE308 · April 2018 (Regular) | 19 | 19 | 100.0% |
| CE308 · December 2019 (Supplementary) | 22 | 22 | 100.0% |
| CE308 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| CE308 · July 2021 (Regular) | 19 | 25 | 76.0% |
| CE308 · May 2019 (Regular) | 14 | 14 | 100.0% |
| CE308 · May 2022 (Supplementary) | 9 | 8 | 112.5% |
| CE308 · May 2023 (Supplementary) | 21 | 21 | 100.0% |
| CE308 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| CE308 · September 2020 (Supplementary) | 18 | 17 | 105.9% |
| CE309 · April 2018 (Supplementary) | 26 | 24 | 108.3% |
| CE309 · December 2017 (Regular) | 11 | 11 | 100.0% |
| CE309 · December 2018 (Regular) | 10 | 10 | 100.0% |
| CE309 · December 2019 (Regular) | 16 | 16 | 100.0% |
| CE309 · December 2023 (Supplementary) | 27 | 26 | 103.8% |
| CE309 · January 2022 (Supplementary) | 25 | 25 | 100.0% |
| CE309 · January 2023 (Supplementary) | 27 | 26 | 103.8% |
| CE309 · May 2019 (Supplementary) | 26 | 24 | 108.3% |
| CE309 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| CE352 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CE352 · July 2021 (Regular) | 46 | 46 | 100.0% |
| CE352 · May 2019 (Regular) | 23 | 23 | 100.0% |
| CE361 · December 2020 (Regular) | 7 | 20 | 35.0% |
| CE361 · January 2022 (Supplementary) | 6 | 5 | 120.0% |
| CE361 · September 2020 (Supplementary) | 27 | 27 | 100.0% |
| CE362 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| CE362 · December 2020 (Regular) | 8 | 8 | 100.0% |
| CE362 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| CE362 · July 2021 (Regular) | 8 | 8 | 100.0% |
| CE362 · May 2022 (Supplementary) | 23 | 23 | 100.0% |
| CE362 · May 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE362 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| CE365 · December 2017 (Regular) | 3 | 3 | 100.0% |
| CE365 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CE365 · December 2019 (Regular) | 6 | 6 | 100.0% |
| CE365 · December 2020 (Regular) | 7 | 21 | 33.3% |
| CE365 · December 2023 (Supplementary) | 6 | 5 | 120.0% |
| CE365 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| CE365 · January 2023 (Supplementary) | 7 | 5 | 140.0% |
| CE365 · June 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE365 · September 2020 (Supplementary) | 29 | 28 | 103.6% |
| CE366 · January 2024 (Supplementary) | 20 | 18 | 111.1% |
| CE366 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CE366 · May 2022 (Supplementary) | 21 | 21 | 100.0% |
| CE366 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| CE366 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| CE371 · December 2017 (Regular) | 11 | 11 | 100.0% |
| CE371 · December 2018 (Regular) | 5 | 5 | 100.0% |
| CE371 · December 2019 (Regular) | 14 | 14 | 100.0% |
| CE371 · December 2020 (Regular) | 11 | 11 | 100.0% |
| CE371 · January 2022 (Supplementary) | 7 | 7 | 100.0% |
| CE371 · January 2023 (Supplementary) | 10 | 10 | 100.0% |
| CE371 · May 2019 (Supplementary) | 30 | 30 | 100.0% |
| CE371 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CE372 · July 2021 (Regular) | 21 | 21 | 100.0% |
| CE374 · April 2018 (Regular) | 16 | 21 | 76.2% |
| CE374 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CE374 · May 2019 (Regular) | 2 | 2 | 100.0% |
| CE401 · August 2021 (Supplementary) | 18 | 18 | 100.0% |
| CE401 · December 2018 (Regular) | 9 | 9 | 100.0% |
| CE401 · December 2019 (Regular) | 8 | 8 | 100.0% |
| CE401 · December 2020 (Regular) | 13 | 17 | 76.5% |
| CE401 · December 2021 (Regular) | 11 | 11 | 100.0% |
| CE401 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| CE401 · January 2023 (Supplementary) | 19 | 19 | 100.0% |
| CE401 · June 2022 (Supplementary) | 18 | 18 | 100.0% |
| CE401 · May 2019 (Supplementary) | 13 | 13 | 100.0% |
| CE401 · May 2024 (Supplementary) | 17 | 17 | 100.0% |
| CE401 · Sept 2020 (Supplementary) | 16 | 15 | 106.7% |
| CE402 · August 2021 (Supplementary) | 12 | 12 | 100.0% |
| CE402 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| CE402 · June 2022 (Regular) | 8 | 8 | 100.0% |
| CE402 · June 2023 (Supplementary) | 14 | 13 | 107.7% |
| CE402 · May 2019 (Regular) | 14 | 13 | 107.7% |
| CE402 · May 2024 (Supplementary) | 10 | 10 | 100.0% |
| CE402 · October 2019 (Supplementary) | 21 | 19 | 110.5% |
| CE402 · October 2022 (Supplementary) | 26 | 25 | 104.0% |
| CE403 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| CE403 · December 2018 (Regular) | 19 | 20 | 95.0% |
| CE403 · December 2019 (Regular) | 13 | 12 | 108.3% |
| CE403 · December 2020 (Regular) | 12 | 13 | 92.3% |
| CE403 · December 2021 (Regular) | 20 | 20 | 100.0% |
| CE403 · December 2023 (Supplementary) | 10 | 9 | 111.1% |
| CE403 · January 2023 (Supplementary) | 17 | 16 | 106.2% |
| CE403 · June 2022 (Supplementary) | 20 | 20 | 100.0% |
| CE403 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CE403 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| CE403 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| CE404 · August 2021 (Supplementary) | 7 | 6 | 116.7% |
| CE404 · January 2024 (Supplementary) | 11 | 10 | 110.0% |
| CE404 · June 2022 (Regular) | 21 | 22 | 95.5% |
| CE404 · June 2023 (Supplementary) | 12 | 11 | 109.1% |
| CE404 · May 2019 (Regular) | 17 | 17 | 100.0% |
| CE404 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| CE404 · October 2019 (Supplementary) | 19 | 19 | 100.0% |
| CE404 · October 2022 (Supplementary) | 9 | 9 | 100.0% |
| CE405 · August 2021 (Supplementary) | 26 | 24 | 108.3% |
| CE405 · December 2018 (Regular) | 13 | 12 | 108.3% |
| CE405 · December 2019 (Regular) | 17 | 17 | 100.0% |
| CE405 · December 2020 (Regular) | 20 | 20 | 100.0% |
| CE405 · December 2021 (Regular) | 18 | 18 | 100.0% |
| CE405 · December 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE405 · January 2023 (Supplementary) | 21 | 21 | 100.0% |
| CE405 · June 2022 (Supplementary) | 2 | 2 | 100.0% |
| CE405 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CE405 · May 2024 (Supplementary) | 6 | 6 | 100.0% |
| CE405 · September 2020 (Supplementary) | 25 | 25 | 100.0% |
| CE407 · August 2021 (Supplementary) | 25 | 24 | 104.2% |
| CE407 · December 2018 (Regular) | 11 | 11 | 100.0% |
| CE407 · December 2019 (Regular) | 8 | 8 | 100.0% |
| CE407 · December 2020 (Regular) | 15 | 15 | 100.0% |
| CE407 · December 2021 (Regular) | 13 | 13 | 100.0% |
| CE407 · December 2023 (Supplementary) | 10 | 10 | 100.0% |
| CE407 · January 2023 (Supplementary) | 11 | 11 | 100.0% |
| CE407 · June 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE407 · May 2019 (Supplementary) | 17 | 17 | 100.0% |
| CE407 · May 2024 (Supplementary) | 21 | 21 | 100.0% |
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
| CE465 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| CE465 · December 2020 (Regular) | 13 | 13 | 100.0% |
| CE465 · December 2021 (Regular) | 14 | 14 | 100.0% |
| CE465 · December 2023 (Supplementary) | 11 | 11 | 100.0% |
| CE465 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| CE465 · June 2022 (Supplementary) | 12 | 12 | 100.0% |
| CE467 · December 2020 (Regular) | 17 | 17 | 100.0% |
| CE469 · December 2018 (Regular) | 5 | 16 | 31.2% |
| CE469 · December 2020 (Regular) | 7 | 7 | 100.0% |
| CE469 · December 2021 (Regular) | 8 | 8 | 100.0% |
| CE469 · December 2023 (Supplementary) | 10 | 9 | 111.1% |
| CE469 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| CE469 · June 2022 (Supplementary) | 13 | 13 | 100.0% |
| CE469 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| CE473 · December 2018 (Regular) | 9 | 8 | 112.5% |
| CE473 · December 2019 (Regular) | 13 | 13 | 100.0% |
| CE473 · December 2020 (Regular) | 14 | 13 | 107.7% |
| CE473 · December 2021 (Regular) | 6 | 6 | 100.0% |
| CE473 · May 2019 (Supplementary) | 5 | 5 | 100.0% |
| CE473 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| CE474 · August 2021 (Supplementary) | 16 | 12 | 133.3% |
| CE474 · Htne 2022 (Regular) | 13 | 13 | 100.0% |
| CE474 · June 2023 (Supplementary) | 13 | 12 | 108.3% |
| CE474 · May 2019 (Regular) | 10 | 10 | 100.0% |
| CE474 · October 2019 (Supplementary) | 23 | 23 | 100.0% |
| CE474 · October 2022 (Supplementary) | 5 | 5 | 100.0% |
| CE482 · June 2022 (Regular) | 100 | 100 | 100.0% |
| CE482 · June 2023 (Supplementary) | 60 | 60 | 100.0% |
| CE482 · May 2019 (Regular) | 5 | 5 | 100.0% |
| CE482 · May 2024 (Supplementary) | 90 | 90 | 100.0% |
| CE482 · October 2022 (Supplementary) | 45 | 45 | 100.0% |
| CE488 · January 2024 (Supplementary) | 17 | 16 | 106.2% |
| CE488 · June 2022 (Regular) | 11 | 11 | 100.0% |
| CE488 · June 2023 (Supplementary) | 22 | 22 | 100.0% |
| CE488 · May 2024 (Supplementary) | 13 | 13 | 100.0% |
| CE488 · October 2022 (Supplementary) | 18 | 18 | 100.0% |
| CE488 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| CET201 · December 2020 (Regular) | 29 | 30 | 96.7% |
| CET201 · December 2022 (Regular) | 10 | 10 | 100.0% |
| CET201 · December 2023 (Regular) | 15 | 15 | 100.0% |
| CET201 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CET201 · December 2025 (Supplementary) | 24 | 23 | 104.3% |
| CET201 · June 2026 (Supplementary) | 33 | 31 | 106.5% |
| CET201 · May 2025 (Regular) | 20 | 20 | 100.0% |
| CET201 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET202 · April 2025 (Regular) | 24 | 25 | 96.0% |
| CET202 · December 2025 (Supplementary) | 23 | 22 | 104.5% |
| CET202 · January 2024 (Supplementary) | 21 | 20 | 105.0% |
| CET202 · July 2021 (Regular) | 22 | 23 | 95.7% |
| CET202 · June 2022 (Regular) | 15 | 14 | 107.1% |
| CET202 · June 2023 (Regular) | 27 | 27 | 100.0% |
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
| CET204 · July 2021 (Regular) | 26 | 25 | 104.0% |
| CET204 · June 2022 (Regular) | 16 | 16 | 100.0% |
| CET204 · June 2023 (Regular) | 16 | 16 | 100.0% |
| CET204 · June 2023 (Supplementary) | 25 | 25 | 100.0% |
| CET204 · May 2024 (Regular) | 17 | 17 | 100.0% |
| CET204 · May 2026 (Supplementary) | 2 | 2 | 100.0% |
| CET205 · December 2020 (Regular) | 5 | 5 | 100.0% |
| CET205 · December 2021 (Regular) | 16 | 16 | 100.0% |
| CET205 · December 2022 (Regular) | 26 | 29 | 89.7% |
| CET205 · December 2023 (Regular) | 10 | 8 | 125.0% |
| CET205 · December 2023 (Supplementary) | 25 | 26 | 96.2% |
| CET205 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| CET205 · June 2026 (Supplementary) | 16 | 16 | 100.0% |
| CET205 · May 2025 (Regular) | 32 | 31 | 103.2% |
| CET205 · November 2024 (Regular) | 13 | 12 | 108.3% |
| CET206 · April 2025 (Regular) | 31 | 31 | 100.0% |
| CET206 · December 2025 (Supplementary) | 24 | 22 | 109.1% |
| CET206 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| CET206 · July 2021 (Regular) | 28 | 29 | 96.6% |
| CET206 · June 2022 (Regular) | 19 | 19 | 100.0% |
| CET206 · June 2023 (Regular) | 27 | 27 | 100.0% |
| CET206 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| CET206 · May 2024 (Regular) | 26 | 26 | 100.0% |
| CET206 · May 2026 (Supplementary) | 16 | 16 | 100.0% |
| CET294 · July 2021 (Regular) | 15 | 15 | 100.0% |
| CET296 · June 2022 (Regular) | 22 | 22 | 100.0% |
| CET296 · June 2023 (Regular) | 22 | 21 | 104.8% |
| CET301 · December 2021 (Regular) | 13 | 13 | 100.0% |
| CET301 · December 2022 (Regular) | 18 | 17 | 105.9% |
| CET301 · December 2023 (Regular) | 11 | 11 | 100.0% |
| CET301 · June 2024 (Supplementary) | 20 | 19 | 105.3% |
| CET301 · June 2026 (Supplementary) | 26 | 24 | 108.3% |
| CET301 · May 2025 (Supplementary) | 20 | 20 | 100.0% |
| CET301 · November 2024 (Regular) | 11 | 10 | 110.0% |
| CET301 · November 2025 (Regular) | 26 | 26 | 100.0% |
| CET302 · December 2025 (Supplementary) | 16 | 16 | 100.0% |
| CET302 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| CET302 · June 2022 (Regular) | 9 | 9 | 100.0% |
| CET302 · June 2023 (Regular) | 13 | 13 | 100.0% |
| CET302 · May 2023 (Supplementary) | 20 | 19 | 105.3% |
| CET302 · May 2024 (Regular) | 10 | 8 | 125.0% |
| CET303 · December 2021 (Regular) | 17 | 30 | 56.7% |
| CET303 · December 2022 (Regular) | 18 | 18 | 100.0% |
| CET303 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CET303 · June 2024 (Supplementary) | 29 | 29 | 100.0% |
| CET303 · June 2026 (Supplementary) | 26 | 26 | 100.0% |
| CET303 · May 2025 (Supplementary) | 28 | 28 | 100.0% |
| CET303 · November 2024 (Regular) | 28 | 28 | 100.0% |
| CET303 · November 2025 (Regular) | 8 | 8 | 100.0% |
| CET304 · December 2025 (Supplementary) | 22 | 22 | 100.0% |
| CET304 · January 2024 (Supplementary) | 27 | 27 | 100.0% |
| CET304 · June 2022 (Regular) | 20 | 20 | 100.0% |
| CET304 · June 2023 (Regular) | 20 | 27 | 74.1% |
| CET304 · May 2023 (Supplementary) | 21 | 21 | 100.0% |
| CET304 · May 2024 (Regular) | 17 | 17 | 100.0% |
| CET305 · December 2021 (Regular) | 25 | 24 | 104.2% |
| CET305 · December 2022 (Regular) | 11 | 30 | 36.7% |
| CET305 · December 2023 (Regular) | 13 | 13 | 100.0% |
| CET305 · June 2024 (Supplementary) | 29 | 29 | 100.0% |
| CET305 · June 2026 (Supplementary) | 31 | 29 | 106.9% |
| CET305 · May 2025 (Regular) | 30 | 30 | 100.0% |
| CET305 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET305 · November 2025 (Regular) | 25 | 25 | 100.0% |
| CET306 · April 2025 (Regular) | 18 | 18 | 100.0% |
| CET306 · December 2025 (Supplementary) | 14 | 14 | 100.0% |
| CET306 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| CET306 · June 2022 (Regular) | 18 | 18 | 100.0% |
| CET306 · June 2023 (Regular) | 15 | 15 | 100.0% |
| CET306 · May 2023 (Supplementary) | 18 | 17 | 105.9% |
| CET306 · May 2024 (Regular) | 8 | 8 | 100.0% |
| CET307 · December 2021 (Regular) | 21 | 28 | 75.0% |
| CET307 · December 2022 (Regular) | 25 | 24 | 104.2% |
| CET307 · December 2023 (Regular) | 20 | 19 | 105.3% |
| CET307 · June 2024 (Supplementary) | 24 | 20 | 120.0% |
| CET307 · June 2026 (Supplementary) | 12 | 10 | 120.0% |
| CET307 · May 2025 (Supplementary) | 26 | 26 | 100.0% |
| CET307 · November 2024 (Regular) | 24 | 24 | 100.0% |
| CET307 · November 2025 (Regular) | 4 | 4 | 100.0% |
| CET309 · December 2021 (Regular) | 20 | 19 | 105.3% |
| CET309 · December 2022 (Regular) | 25 | 26 | 96.2% |
| CET309 · December 2023 (Regular) | 26 | 24 | 108.3% |
| CET309 · June 2024 (Supplementary) | 23 | 23 | 100.0% |
| CET309 · June 2026 (Supplementary) | 2 | 2 | 100.0% |
| CET309 · May 2025 (Regular) | 22 | 21 | 104.8% |
| CET309 · November 2024 (Regular) | 20 | 18 | 111.1% |
| CET309 · November 2025 (Regular) | 21 | 21 | 100.0% |
| CET332 · April 2025 (Regular) | 30 | 29 | 103.4% |
| CET332 · May 2024 (Regular) | 22 | 30 | 73.3% |
| CET352 · April 2025 (Regular) | 25 | 28 | 89.3% |
| CET352 · June 2022 (Regular) | 25 | 25 | 100.0% |
| CET352 · June 2023 (Regular) | 15 | 15 | 100.0% |
| CET352 · May 2023 (Supplementary) | 22 | 22 | 100.0% |
| CET362 · April 2025 (Regular) | 28 | 28 | 100.0% |
| CET362 · June 2022 (Regular) | 20 | 20 | 100.0% |
| CET362 · June 2023 (Regular) | 18 | 18 | 100.0% |
| CET362 · May 2023 (Supplementary) | 17 | 17 | 100.0% |
| CET362 · May 2024 (Regular) | 13 | 13 | 100.0% |
| CET395 · December 2024 (Regular) | 25 | 25 | 100.0% |
| CET396 · June 2022 (Regular) | 21 | 21 | 100.0% |
| CET401 · April 2025 (Supplementary) | 12 | 12 | 100.0% |
| CET401 · December 2022 (Regular) | 12 | 21 | 57.1% |
| CET401 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CET401 · May 2023 (Supplementary) | 22 | 21 | 104.8% |
| CET401 · May 2024 (Supplementary) | 21 | 21 | 100.0% |
| CET401 · May 2026 (Supplementary) | 22 | 22 | 100.0% |
| CET401 · November 2024 (Regular) | 12 | 12 | 100.0% |
| CET402 · August 2024 (Supplementary) | 14 | 14 | 100.0% |
| CET402 · June 2023 (Regular) | 20 | 20 | 100.0% |
| CET402 · May 2024 (Regular) | 10 | 10 | 100.0% |
| CET402 · October 2023 (Supplementary) | 13 | 13 | 100.0% |
| CET402 · September 2025 (Supplementary) | 6 | 6 | 100.0% |
| CET402 · September 2026 (Supplementary) | 21 | 16 | 131.2% |
| CET415 · April 2025 (Supplementary) | 28 | 28 | 100.0% |
| CET415 · December 2022 (Regular) | 18 | 16 | 112.5% |
| CET415 · December 2023 (Regular) | 18 | 23 | 78.3% |
| CET415 · May 2023 (Supplementary) | 25 | 21 | 119.0% |
| CET415 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CET415 · May 2026 (Supplementary) | 23 | 23 | 100.0% |
| CET415 · November 2025 (Regular) | 27 | 27 | 100.0% |
| CET423 · April 2025 (Supplementary) | 23 | 22 | 104.5% |
| CET423 · December 1000 (Regular) | 23 | 29 | 79.3% |
| CET423 · December 2022 (Regular) | 12 | 30 | 40.0% |
| CET423 · May 2023 (Supplementary) | 19 | 18 | 105.6% |
| CET423 · May 2024 (Supplementary) | 30 | 30 | 100.0% |
| CET423 · May 2026 (Supplementary) | 21 | 21 | 100.0% |
| CET423 · November 2024 (Regular) | 24 | 24 | 100.0% |
| CET423 · November 2025 (Regular) | 24 | 24 | 100.0% |
| CET436 · May 2024 (Regular) | 0 | 19 | 0.0% |
| CET438 · April 2025 (Regular) | 10 | 9 | 111.1% |
| CET438 · April 2026 (Regular) | 11 | 11 | 100.0% |
| CET445 · April 2025 (Supplementary) | 15 | 13 | 115.4% |
| CET445 · December 2022 (Regular) | 9 | 9 | 100.0% |
| CET445 · December 2023 (Regular) | 21 | 26 | 80.8% |
| CET445 · May 2023 (Supplementary) | 11 | 9 | 122.2% |
| CET445 · May 2024 (Supplementary) | 11 | 11 | 100.0% |
| CET445 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CET445 · November 2025 (Regular) | 10 | 10 | 100.0% |
| CET453 · December 2023 (Regular) | 23 | 27 | 85.2% |
| CET453 · May 2026 (Supplementary) | 21 | 21 | 100.0% |
| CET453 · November 2024 (Regular) | 22 | 21 | 104.8% |
| CET454 · May 2024 (Regular) | 15 | 13 | 115.4% |
| CET456 · June 2023 (Regular) | 20 | 19 | 105.3% |
| CET456 · May 2024 (Regular) | 14 | 30 | 46.7% |
| CET456 · October 2023 (Supplementary) | 24 | 23 | 104.3% |
| CET456 · September 2025 (Supplementary) | 12 | 12 | 100.0% |
| CET456 · September 2026 (Supplementary) | 25 | 22 | 113.6% |
| CET458 · June 2023 (Regular) | 23 | 22 | 104.5% |
| CET458 · May 2024 (Regular) | 9 | 9 | 100.0% |
| CET458 · October 2023 (Supplementary) | 23 | 23 | 100.0% |
| CET458 · September 2025 (Supplementary) | 30 | 30 | 100.0% |
| CET458 · September 2026 (Supplementary) | 17 | 14 | 121.4% |
| CET464 · August 2024 (Supplementary) | 17 | 17 | 100.0% |
| CET464 · June 2023 (Regular) | 23 | 23 | 100.0% |
| CET464 · May 2024 (Regular) | 25 | 27 | 92.6% |
| CET464 · October 2023 (Supplementary) | 25 | 22 | 113.6% |
| CET464 · September 2025 (Supplementary) | 6 | 6 | 100.0% |
| CET464 · September 2026 (Supplementary) | 22 | 20 | 110.0% |
| CET468 · August 2024 (Supplementary) | 18 | 17 | 105.9% |
| CET468 · May 2024 (Regular) | 13 | 12 | 108.3% |
| CET476 · April 2025 (Regular) | 1 | 9 | 11.1% |
| CET476 · April 2026 (Regular) | 0 | 12 | 0.0% |
| CET499 · December 2023 (Regular) | 19 | 19 | 100.0% |
| CH307 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| CH401 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH403 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH407 · December 2021 (Regular) | 10 | 9 | 111.1% |
| CH409 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CH467 · December 2021 (Regular) | 8 | 8 | 100.0% |
| CHT204 · July 2021 (Regular) | 1 | 12 | 8.3% |
| CS100 · April 2018 (Regular) | 144 | 144 | 100.0% |
| CS100 · May 2019 (Regular) | 102 | 96 | 106.2% |
| CS201 · April 2018 (Supplementary) | 31 | 31 | 100.0% |
| CS201 · December 2017 (Regular) | 11 | 10 | 110.0% |
| CS201 · December 2018 (Regular) | 26 | 25 | 104.0% |
| CS201 · December 2019 (Regular) | 22 | 22 | 100.0% |
| CS201 · December 2020 (Supplementary) | 32 | 31 | 103.2% |
| CS201 · December 2023 (Supplementary) | 19 | 17 | 111.8% |
| CS201 · Decembet 2022 (Supplementary) | 12 | 10 | 120.0% |
| CS201 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| CS201 · May 2019 (Supplementary) | 19 | 19 | 100.0% |
| CS201 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS201 · September 2020 (Supplementary) | 32 | 32 | 100.0% |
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
| CS203 · December 2017 (Regular) | 14 | 13 | 107.7% |
| CS203 · December 2018 (Regular) | 14 | 14 | 100.0% |
| CS203 · December 2019 (Regular) | 5 | 5 | 100.0% |
| CS203 · December 2022 (Supplementary) | 9 | 9 | 100.0% |
| CS203 · December 2023 (Supplementary) | 19 | 18 | 105.6% |
| CS203 · Decembet 2020 (Supplementary) | 20 | 19 | 105.3% |
| CS203 · January 2022 (Supplementary) | 4 | 4 | 100.0% |
| CS203 · June 2024 (Supplementary) | 31 | 22 | 140.9% |
| CS203 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| CS203 · September 2020 (Supplementary) | 9 | 9 | 100.0% |
| CS204 · April 2018 (Regular) | 23 | 22 | 104.5% |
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
| CS205 · December 2022 (Supplementary) | 30 | 28 | 107.1% |
| CS205 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| CS205 · January 2022 (Supplementary) | 18 | 16 | 112.5% |
| CS205 · June 2024 (Supplementary) | 21 | 20 | 105.0% |
| CS205 · May 2019 (Supplementary) | 16 | 17 | 94.1% |
| CS205 · September 2020 (Supplementary) | 26 | 25 | 104.0% |
| CS206 · April 2018 (Regular) | 19 | 18 | 105.6% |
| CS206 · August 2021 (Supplementary) | 29 | 29 | 100.0% |
| CS206 · December 2018 (Supplementary) | 8 | 7 | 114.3% |
| CS206 · December 2019 (Supplementary) | 34 | 30 | 113.3% |
| CS206 · January 2024 (Supplementary) | 32 | 32 | 100.0% |
| CS206 · June 2022 (Supplementary) | 4 | 4 | 100.0% |
| CS206 · May 2019 (Regular) | 15 | 14 | 107.1% |
| CS206 · May 2023 (Supplementary) | 31 | 29 | 106.9% |
| CS206 · May 2024 (Supplementary) | 23 | 23 | 100.0% |
| CS206 · September 2020 (Supplementary) | 29 | 29 | 100.0% |
| CS207 · April 2018 (Supplementary) | 4 | 3 | 133.3% |
| CS207 · December 2017 (Regular) | 3 | 3 | 100.0% |
| CS207 · December 2018 (Regular) | 19 | 20 | 95.0% |
| CS207 · December 2019 (Regular) | 8 | 29 | 27.6% |
| CS207 · December 2020 (Supplementary) | 25 | 25 | 100.0% |
| CS207 · December 2022 (Supplementary) | 13 | 13 | 100.0% |
| CS207 · December 2023 (Supplementary) | 29 | 29 | 100.0% |
| CS207 · January 2022 (Regular) | 14 | 14 | 100.0% |
| CS207 · June 2024 (Supplementary) | 29 | 31 | 93.5% |
| CS207 · May 2019 (Supplementary) | 30 | 29 | 103.4% |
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
| CS301 · December 2017 (Regular) | 16 | 14 | 114.3% |
| CS301 · December 2018 (Regular) | 24 | 24 | 100.0% |
| CS301 · December 2019 (Regular) | 16 | 16 | 100.0% |
| CS301 · December 2020 (Regular) | 15 | 15 | 100.0% |
| CS301 · December 2023 (Supplementary) | 4 | 4 | 100.0% |
| CS301 · January 2022 (Supplementary) | 4 | 3 | 133.3% |
| CS301 · January 2023 (Supplementary) | 31 | 31 | 100.0% |
| CS301 · June 2024 (Supplementary) | 3 | 2 | 150.0% |
| CS301 · May 2019 (Regular) | 17 | 17 | 100.0% |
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
| CS305 · December 2017 (Regular) | 10 | 9 | 111.1% |
| CS305 · December 2018 (Regular) | 17 | 17 | 100.0% |
| CS305 · December 2019 (Regular) | 11 | 11 | 100.0% |
| CS305 · December 2020 (Regular) | 18 | 29 | 62.1% |
| CS305 · December 2023 (Supplementary) | 6 | 6 | 100.0% |
| CS305 · January 2022 (Supplementary) | 12 | 12 | 100.0% |
| CS305 · January 2023 (Supplementary) | 15 | 14 | 107.1% |
| CS305 · June 2024 (Supplementary) | 5 | 4 | 125.0% |
| CS305 · May 2019 (Supplementary) | 18 | 18 | 100.0% |
| CS305 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| CS306 · April 2018 (Regular) | 21 | 21 | 100.0% |
| CS306 · December 2019 (Supplementary) | 16 | 15 | 106.7% |
| CS306 · January 2024 (Supplementary) | 29 | 29 | 100.0% |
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
| CS308 · April 2018 (Regular) | 22 | 32 | 68.8% |
| CS308 · December 2019 (Supplementary) | 16 | 37 | 43.2% |
| CS308 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| CS308 · July 2021 (Regular) | 7 | 32 | 21.9% |
| CS308 · May 2019 (Regular) | 23 | 23 | 100.0% |
| CS308 · May 2022 (Supplementary) | 6 | 5 | 120.0% |
| CS308 · May 2023 (Supplementary) | 18 | 15 | 120.0% |
| CS308 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| CS308 · September 2020 (Supplementary) | 29 | 29 | 100.0% |
| CS309 · April 2018 (Supplementary) | 2 | 2 | 100.0% |
| CS309 · December 2017 (Regular) | 13 | 13 | 100.0% |
| CS309 · December 2019 (Regular) | 23 | 29 | 79.3% |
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
| CS367 · December 2019 (Regular) | 6 | 31 | 19.4% |
| CS367 · January 2022 (Supplementary) | 1 | 1 | 100.0% |
| CS367 · January 2023 (Supplementary) | 18 | 17 | 105.9% |
| CS367 · May 2019 (Supplementary) | 32 | 30 | 106.7% |
| CS367 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS368 · April 2018 (Regular) | 10 | 9 | 111.1% |
| CS368 · December 2019 (Supplementary) | 21 | 20 | 105.0% |
| CS368 · January 2024 (Supplementary) | 12 | 11 | 109.1% |
| CS368 · July 2021 (Regular) | 29 | 29 | 100.0% |
| CS368 · May 2019 (Regular) | 22 | 32 | 68.8% |
| CS368 · May 2022 (Supplementary) | 21 | 20 | 105.0% |
| CS368 · May 2023 (Supplementary) | 23 | 22 | 104.5% |
| CS368 · May 2024 (Supplementary) | 32 | 31 | 103.2% |
| CS368 · September 2020 (Supplementary) | 20 | 18 | 111.1% |
| CS372 · April 2018 (Regular) | 13 | 13 | 100.0% |
| CS372 · May 2019 (Regular) | 4 | 4 | 100.0% |
| CS401 · December 2018 (Regular) | 23 | 29 | 79.3% |
| CS401 · December 2019 (Regular) | 30 | 30 | 100.0% |
| CS401 · December 2020 (Regular) | 21 | 21 | 100.0% |
| CS401 · December 2021 (Regular) | 18 | 18 | 100.0% |
| CS401 · December 2023 (Supplementary) | 27 | 24 | 112.5% |
| CS401 · January 2023 (Supplementary) | 22 | 21 | 104.8% |
| CS401 · June 2022 (Supplementary) | 21 | 18 | 116.7% |
| CS401 · May 2019 (Supplementary) | 28 | 27 | 103.7% |
| CS401 · May 2024 (Supplementary) | 20 | 20 | 100.0% |
| CS401 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| CS402 · August 2021 (Supplementary) | 17 | 15 | 113.3% |
| CS402 · January 2024 (Supplementary) | 28 | 27 | 103.7% |
| CS402 · June 2022 (Regular) | 26 | 26 | 100.0% |
| CS402 · June 2023 (Supplementary) | 23 | 24 | 95.8% |
| CS402 · May 2024 (Supplementary) | 24 | 23 | 104.3% |
| CS402 · October 2019 (Supplementary) | 11 | 9 | 122.2% |
| CS402 · October 2022 (Supplementary) | 10 | 25 | 40.0% |
| CS402 · September 2020 (Supplementary) | 28 | 25 | 112.0% |
| CS403 · August 2021 (Supplementary) | 10 | 10 | 100.0% |
| CS403 · December 2018 (Regular) | 9 | 29 | 31.0% |
| CS403 · December 2019 (Regular) | 14 | 13 | 107.7% |
| CS403 · December 2020 (Regular) | 25 | 26 | 96.2% |
| CS403 · December 2021 (Regular) | 21 | 21 | 100.0% |
| CS403 · December 2023 (Supplementary) | 16 | 28 | 57.1% |
| CS403 · January 2023 (Supplementary) | 27 | 26 | 103.8% |
| CS403 · June 2022 (Supplementary) | 17 | 16 | 106.2% |
| CS403 · June 2024 (Supplementary) | 26 | 24 | 108.3% |
| CS403 · May 2019 (Supplementary) | 22 | 17 | 129.4% |
| CS403 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
| CS404 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| CS404 · January 2024 (Supplementary) | 21 | 27 | 77.8% |
| CS404 · June 2022 (Regular) | 16 | 16 | 100.0% |
| CS404 · June 2023 (Supplementary) | 28 | 28 | 100.0% |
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
| CS405 · June 2024 (Supplementary) | 26 | 29 | 89.7% |
| CS405 · Lune 2022 (Supplementary) | 26 | 25 | 104.0% |
| CS405 · May 2019 (Supplementary) | 22 | 21 | 104.8% |
| CS405 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| CS407 · August 2021 (Supplementary) | 22 | 20 | 110.0% |
| CS407 · December 2018 (Regular) | 11 | 11 | 100.0% |
| CS407 · December 2019 (Regular) | 15 | 28 | 53.6% |
| CS407 · December 2020 (Regular) | 28 | 28 | 100.0% |
| CS407 · December 2021 (Regular) | 19 | 19 | 100.0% |
| CS407 · December 2023 (Supplementary) | 14 | 13 | 107.7% |
| CS407 · January 2023 (Supplementary) | 27 | 25 | 108.0% |
| CS407 · June 2022 (Supplementary) | 30 | 30 | 100.0% |
| CS407 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| CS407 · May 2024 (Supplementary) | 27 | 27 | 100.0% |
| CS407 · September 2020 (Supplementary) | 26 | 27 | 96.3% |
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
| CS465 · January 2023 (Supplementary) | 26 | 25 | 104.0% |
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
| CS467 · June 2022 (Supplementary) | 26 | 25 | 104.0% |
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
| CS472 · May 2019 (Regular) | 27 | 24 | 112.5% |
| CS472 · May 2024 (Supplementary) | 18 | 13 | 138.5% |
| CS472 · October 2019 (Supplementary) | 25 | 21 | 119.0% |
| CS472 · October 2022 (Supplementary) | 29 | 26 | 111.5% |
| CS472 · September 2020 (Supplementary) | 28 | 23 | 121.7% |
| CST201 · December 2020 (Regular) | 40 | 40 | 100.0% |
| CST201 · December 2021 (Regular) | 40 | 40 | 100.0% |
| CST201 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST201 · December 2023 (Regular) | 32 | 32 | 100.0% |
| CST201 · December 2023 (Supplementary) | 60 | 58 | 103.4% |
| CST201 · December 2025 (Supplementary) | 60 | 58 | 103.4% |
| CST201 · June 2026 (Supplementary) | 26 | 26 | 100.0% |
| CST201 · May 2025 (Supplementary) | 64 | 62 | 103.2% |
| CST201 · November 2024 (Regular) | 40 | 40 | 100.0% |
| CST202 · April 2025 (Regular) | 24 | 24 | 100.0% |
| CST202 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST202 · January 2026 (Supplementary) | 28 | 28 | 100.0% |
| CST202 · July 2021 (Regular) | 19 | 19 | 100.0% |
| CST202 · June 2022 (Regular) | 21 | 21 | 100.0% |
| CST202 · June 2023 (Regular) | 25 | 25 | 100.0% |
| CST202 · June 2023 (Supplementary) | 29 | 28 | 103.6% |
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
| CST204 · April 2025 (Regular) | 27 | 29 | 93.1% |
| CST204 · December 2025 (Supplementary) | 9 | 9 | 100.0% |
| CST204 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| CST204 · July 2021 (Regular) | 22 | 22 | 100.0% |
| CST204 · June 2022 (Regular) | 36 | 36 | 100.0% |
| CST204 · June 2023 (Regular) | 10 | 9 | 111.1% |
| CST204 · June 2023 (Supplementary) | 28 | 28 | 100.0% |
| CST204 · June 2024 (Regular) | 25 | 25 | 100.0% |
| CST204 · May 2026 (Supplementary) | 2 | 2 | 100.0% |
| CST205 · December 2020 (Regular) | 25 | 25 | 100.0% |
| CST205 · December 2021 (Regular) | 26 | 25 | 104.0% |
| CST205 · December 2022 (Regular) | 10 | 9 | 111.1% |
| CST205 · December 2023 (Regular) | 11 | 11 | 100.0% |
| CST205 · December 2023 (Supplementary) | 30 | 30 | 100.0% |
| CST205 · December 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST205 · June 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST205 · May 2025 (Regular) | 33 | 33 | 100.0% |
| CST205 · November 2024 (Regular) | 23 | 30 | 76.7% |
| CST206 · April 2025 (Regular) | 19 | 19 | 100.0% |
| CST206 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| CST206 · January 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST206 · July 2021 (Regular) | 13 | 13 | 100.0% |
| CST206 · June 2022 (Regular) | 27 | 27 | 100.0% |
| CST206 · June 2023 (Regular) | 33 | 33 | 100.0% |
| CST206 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| CST281 · December 2020 (Regular) | 17 | 18 | 94.4% |
| CST281 · December 2021 (Regular) | 20 | 34 | 58.8% |
| CST281 · December 2022 (Regular) | 0 | 25 | 0.0% |
| CST281 · December 2023 (Regular) | 25 | 27 | 92.6% |
| CST281 · December 2024 (Regular) | 25 | 24 | 104.2% |
| CST282 · July 2021 (Regular) | 0 | 16 | 0.0% |
| CST282 · June 2023 (Regular) | 0 | 19 | 0.0% |
| CST283 · December 2020 (Regular) | 10 | 10 | 100.0% |
| CST283 · December 2021 (Regular) | 21 | 34 | 61.8% |
| CST283 · December 2022 (Regular) | 9 | 21 | 42.9% |
| CST283 · December 2023 (Regular) | 1 | 8 | 12.5% |
| CST283 · December 2024 (Regular) | 22 | 22 | 100.0% |
| CST284 · June 2022 (Regular) | 38 | 58 | 65.5% |
| CST284 · June 2023 (Regular) | 0 | 62 | 0.0% |
| CST284 · May 2025 (Regular) | 32 | 48 | 66.7% |
| CST285 · December 2020 (Regular) | 22 | 23 | 95.7% |
| CST292 · July 2021 (Regular) | 23 | 23 | 100.0% |
| CST292 · June 2022 (Regular) | 6 | 28 | 21.4% |
| CST292 · June 2023 (Regular) | 9 | 9 | 100.0% |
| CST292 · May 2025 (Regular) | 22 | 27 | 81.5% |
| CST294 · July 2021 (Regular) | 11 | 23 | 47.8% |
| CST294 · May 2025 (Regular) | 25 | 28 | 89.3% |
| CST301 · December 2021 (Regular) | 22 | 21 | 104.8% |
| CST301 · December 2022 (Regular) | 16 | 15 | 106.7% |
| CST301 · December 2023 (Regular) | 19 | 19 | 100.0% |
| CST301 · June 2024 (Supplementary) | 30 | 29 | 103.4% |
| CST301 · June 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST301 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST301 · November 2024 (Regular) | 28 | 29 | 96.6% |
| CST301 · November 2025 (Regular) | 6 | 6 | 100.0% |
| CST302 · December 2025 (Supplementary) | 25 | 22 | 113.6% |
| CST302 · January 2024 (Supplementary) | 29 | 29 | 100.0% |
| CST302 · June 2022 (Regular) | 21 | 20 | 105.0% |
| CST302 · June 2023 (Regular) | 24 | 24 | 100.0% |
| CST302 · May 2023 (Supplementary) | 30 | 29 | 103.4% |
| CST302 · May 2024 (Regular) | 22 | 22 | 100.0% |
| CST303 · Decdmber 2023 (Regular) | 27 | 26 | 103.8% |
| CST303 · December 2021 (Regular) | 21 | 21 | 100.0% |
| CST303 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST303 · June 2024 (Supplementary) | 30 | 27 | 111.1% |
| CST303 · June 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST303 · November 2024 (Regular) | 16 | 30 | 53.3% |
| CST303 · November 2025 (Regular) | 16 | 15 | 106.7% |
| CST304 · December 2025 (Supplementary) | 30 | 29 | 103.4% |
| CST304 · January 2024 (Supplementary) | 8 | 9 | 88.9% |
| CST304 · June 2022 (Regular) | 26 | 26 | 100.0% |
| CST304 · June 2023 (Regular) | 23 | 23 | 100.0% |
| CST304 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| CST304 · May 2024 (Regular) | 26 | 30 | 86.7% |
| CST305 · December 2021 (Regular) | 17 | 17 | 100.0% |
| CST305 · December 2022 (Regular) | 25 | 24 | 104.2% |
| CST305 · December 2023 (Regular) | 27 | 27 | 100.0% |
| CST305 · June 2024 (Supplementary) | 30 | 30 | 100.0% |
| CST305 · June 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST305 · May 2025 (Regular) | 29 | 29 | 100.0% |
| CST305 · November 2024 (Regular) | 21 | 20 | 105.0% |
| CST305 · November 2025 (Regular) | 5 | 5 | 100.0% |
| CST306 · April 2025 (Regular) | 28 | 28 | 100.0% |
| CST306 · December 2025 (Supplementary) | 2 | 2 | 100.0% |
| CST306 · January 2024 (Supplementary) | 9 | 10 | 90.0% |
| CST306 · June 2022 (Regular) | 27 | 30 | 90.0% |
| CST306 · June 2023 (Regular) | 14 | 13 | 107.7% |
| CST306 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| CST306 · May 2024 (Regular) | 12 | 12 | 100.0% |
| CST307 · December 2021 (Regular) | 20 | 20 | 100.0% |
| CST307 · December 2022 (Regular) | 11 | 11 | 100.0% |
| CST307 · December 2023 (Regular) | 21 | 21 | 100.0% |
| CST307 · June 2024 (Supplementary) | 30 | 30 | 100.0% |
| CST307 · June 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST307 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST307 · November 2024 (Regular) | 26 | 29 | 89.7% |
| CST307 · November 2025 (Regular) | 30 | 29 | 103.4% |
| CST309 · December 2021 (Regular) | 26 | 30 | 86.7% |
| CST309 · December 2022 (Regular) | 24 | 24 | 100.0% |
| CST309 · December 2023 (Regular) | 20 | 20 | 100.0% |
| CST309 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST309 · June 2026 (Supplementary) | 30 | 28 | 107.1% |
| CST309 · May 2025 (Regular) | 30 | 30 | 100.0% |
| CST309 · November 2024 (Regular) | 21 | 21 | 100.0% |
| CST309 · November 2025 (Regular) | 7 | 7 | 100.0% |
| CST362 · April 2025 (Regular) | 32 | 32 | 100.0% |
| CST362 · December 2025 (Supplementary) | 33 | 33 | 100.0% |
| CST362 · January 2024 (Supplementary) | 34 | 31 | 109.7% |
| CST362 · June 2022 (Regular) | 24 | 23 | 104.3% |
| CST362 · June 2023 (Regular) | 29 | 29 | 100.0% |
| CST362 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| CST372 · April 2026 (Regular) | 19 | 19 | 100.0% |
| CST381 · December 2021 (Regular) | 10 | 10 | 100.0% |
| CST381 · December 2023 (Regular) | 24 | 28 | 85.7% |
| CST382 · June 2022 (Regular) | 20 | 26 | 76.9% |
| CST382 · May 2025 (Regular) | 29 | 29 | 100.0% |
| CST393 · December 2021 (Regular) | 15 | 15 | 100.0% |
| CST393 · December 2022 (Regular) | 15 | 15 | 100.0% |
| CST393 · December 2023 (Regular) | 23 | 23 | 100.0% |
| CST393 · December 2024 (Regular) | 23 | 22 | 104.5% |
| CST394 · June 2023 (Regular) | 23 | 30 | 76.7% |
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
| CST401 · May 2026 (Supplementary) | 30 | 25 | 120.0% |
| CST401 · November 2024 (Regular) | 29 | 29 | 100.0% |
| CST401 · November 2025 (Regular) | 6 | 6 | 100.0% |
| CST402 · August 2024 (Supplementary) | 30 | 29 | 103.4% |
| CST402 · June 2023 (Regular) | 25 | 29 | 86.2% |
| CST402 · May 2024 (Regular) | 23 | 23 | 100.0% |
| CST402 · October 2023 (Supplementary) | 30 | 29 | 103.4% |
| CST402 · September 2025 (Supplementary) | 30 | 29 | 103.4% |
| CST402 · September 2026 (Supplementary) | 30 | 30 | 100.0% |
| CST413 · December 2022 (Regular) | 64 | 64 | 100.0% |
| CST413 · December 2023 (Regular) | 60 | 60 | 100.0% |
| CST413 · May 2023 (Supplementary) | 48 | 46 | 104.3% |
| CST413 · May 2024 (Supplementary) | 56 | 56 | 100.0% |
| CST413 · November 2024 (Regular) | 60 | 60 | 100.0% |
| CST413 · November 2025 (Regular) | 72 | 70 | 102.9% |
| CST423 · April 2025 (Supplementary) | 27 | 30 | 90.0% |
| CST423 · December 2023 (Regular) | 21 | 21 | 100.0% |
| CST423 · May 2024 (Supplementary) | 30 | 30 | 100.0% |
| CST423 · November 2024 (Regular) | 28 | 29 | 96.6% |
| CST426 · April 2025 (Regular) | 13 | 13 | 100.0% |
| CST428 · September 2025 (Supplementary) | 11 | 10 | 110.0% |
| CST428 · September 2026 (Supplementary) | 23 | 22 | 104.5% |
| CST433 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST433 · December 2023 (Regular) | 27 | 26 | 103.8% |
| CST433 · May 2023 (Supplementary) | 30 | 29 | 103.4% |
| CST433 · May 2024 (Supplementary) | 30 | 29 | 103.4% |
| CST433 · November 2024 (Regular) | 25 | 30 | 83.3% |
| CST438 · August 2024 (Supplementary) | 26 | 24 | 108.3% |
| CST438 · June 2023 (Regular) | 10 | 10 | 100.0% |
| CST438 · May 2024 (Regular) | 30 | 30 | 100.0% |
| CST438 · October 2023 (Supplementary) | 20 | 20 | 100.0% |
| CST444 · August 2024 (Supplementary) | 20 | 20 | 100.0% |
| CST444 · June 2023 (Regular) | 28 | 28 | 100.0% |
| CST444 · May 2024 (Regular) | 26 | 25 | 104.0% |
| CST444 · September 2026 (Supplementary) | 25 | 25 | 100.0% |
| CST454 · August 2024 (Supplementary) | 46 | 46 | 100.0% |
| CST454 · May 2024 (Regular) | 50 | 48 | 104.2% |
| CST458 · August 2024 (Supplementary) | 38 | 38 | 100.0% |
| CST458 · June 2023 (Regular) | 40 | 40 | 100.0% |
| CST458 · May 2024 (Regular) | 52 | 52 | 100.0% |
| CST463 · April 2025 (Supplementary) | 25 | 24 | 104.2% |
| CST463 · December 2022 (Regular) | 26 | 26 | 100.0% |
| CST463 · December 2023 (Regular) | 27 | 27 | 100.0% |
| CST463 · May 2024 (Supplementary) | 30 | 30 | 100.0% |
| CST463 · May 2026 (Supplementary) | 20 | 19 | 105.3% |
| CST463 · November 2024 (Regular) | 17 | 17 | 100.0% |
| CST463 · November 2025 (Regular) | 4 | 4 | 100.0% |
| CST464 · August 2024 (Supplementary) | 13 | 14 | 92.9% |
| CST464 · June 2023 (Regular) | 28 | 29 | 96.6% |
| CST464 · May 2024 (Regular) | 29 | 29 | 100.0% |
| CST464 · October 2023 (Supplementary) | 26 | 26 | 100.0% |
| CST466 · June 2023 (Regular) | 19 | 19 | 100.0% |
| CST466 · May 2024 (Regular) | 24 | 24 | 100.0% |
| CST466 · October 2023 (Supplementary) | 12 | 12 | 100.0% |
| CST466 · September 2026 (Supplementary) | 24 | 24 | 100.0% |
| CST468 · May 2024 (Regular) | 34 | 32 | 106.2% |
| CST473 · April 2025 (Supplementary) | 22 | 22 | 100.0% |
| CST473 · December 2023 (Regular) | 21 | 20 | 105.0% |
| CST473 · May 2026 (Supplementary) | 26 | 25 | 104.0% |
| CST473 · November 2024 (Regular) | 26 | 26 | 100.0% |
| CST476 · June 2023 (Regular) | 56 | 60 | 93.3% |
| CST476 · May 2024 (Regular) | 34 | 34 | 100.0% |
| CST476 · October 2023 (Supplementary) | 48 | 46 | 104.3% |
| CY100 · April 2018 (Regular) | 180 | 174 | 103.4% |
| CY100 · December 2017 (Regular) | 0 | 138 | 0.0% |
| CY100 · December 2018 (Regular) | 0 | 66 | 0.0% |
| CY100 · December 2019 (Regular) | 66 | 174 | 37.9% |
| CY100 · May 2019 (Regular) | 6 | 138 | 4.3% |
| CYT100 · December 2019 (Regular) | 91 | 91 | 100.0% |
| CYT100 · December 2020 (Regular) | 168 | 168 | 100.0% |
| CYT100 · December 2021 (Regular) | 112 | 105 | 106.7% |
| CYT100 · December 2022 (Regular) | 196 | 196 | 100.0% |
| CYT100 · December 2023 (Regular) | 105 | 105 | 100.0% |
| CYT100 · July 2021 (Regular) | 147 | 147 | 100.0% |
| CYT100 · June 2022 (Regular) | 126 | 126 | 100.0% |
| CYT100 · June 2023 (Regular) | 77 | 77 | 100.0% |
| CYT100 · May 2024 (Regular) | 182 | 182 | 100.0% |
| CYT100 · May 2025 (Regular) | 203 | 210 | 96.7% |
| EC100 · April 2018 (Regular) | 0 | 72 | 0.0% |
| EC100 · December 2017 (Regular) | 0 | 174 | 0.0% |
| EC100 · December 2018 (Regular) | 0 | 168 | 0.0% |
| EC100 · May 2019 (Regular) | 0 | 108 | 0.0% |
| EC201 · April 2018 (Supplementary) | 18 | 15 | 120.0% |
| EC201 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EC201 · December 2018 (Regular) | 8 | 8 | 100.0% |
| EC201 · December 2019 (Regular) | 16 | 15 | 106.7% |
| EC201 · December 2020 (Supplementary) | 6 | 6 | 100.0% |
| EC201 · December 2022 (Supplementary) | 10 | 10 | 100.0% |
| EC201 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| EC201 · January 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC201 · June 2024 (Supplementary) | 10 | 10 | 100.0% |
| EC201 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| EC201 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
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
| EC203 · May 2019 (Supplementary) | 24 | 23 | 104.3% |
| EC203 · September 2020 (Supplementary) | 24 | 23 | 104.3% |
| EC204 · April 2018 (Regular) | 9 | 9 | 100.0% |
| EC204 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| EC204 · December 2018 (Supplementary) | 6 | 6 | 100.0% |
| EC204 · December 2019 (Supplementary) | 25 | 25 | 100.0% |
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
| EC205 · September 2020 (Supplementary) | 17 | 21 | 81.0% |
| EC206 · April 2018 (Regular) | 20 | 20 | 100.0% |
| EC206 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC206 · December 2018 (Supplementary) | 10 | 10 | 100.0% |
| EC206 · December 2019 (Supplementary) | 26 | 26 | 100.0% |
| EC206 · January 2024 (Supplementary) | 6 | 6 | 100.0% |
| EC206 · June 2022 (Supplementary) | 18 | 21 | 85.7% |
| EC206 · May 2019 (Regular) | 4 | 4 | 100.0% |
| EC206 · May 2023 (Supplementary) | 19 | 19 | 100.0% |
| EC206 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · December 2017 (Regular) | 16 | 16 | 100.0% |
| EC207 · December 2018 (Regular) | 20 | 20 | 100.0% |
| EC207 · December 2019 (Regular) | 14 | 13 | 107.7% |
| EC207 · December 2020 (Supplementary) | 2 | 2 | 100.0% |
| EC207 · December 2022 (Supplementary) | 18 | 18 | 100.0% |
| EC207 · December 2023 (Supplementary) | 18 | 18 | 100.0% |
| EC207 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| EC207 · June 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC207 · May 2019 (Supplementary) | 16 | 16 | 100.0% |
| EC207 · September 2020 (Supplementary) | 20 | 20 | 100.0% |
| EC208 · April 2018 (Regular) | 6 | 6 | 100.0% |
| EC208 · August 2021 (Supplementary) | 17 | 17 | 100.0% |
| EC208 · December 2018 (Supplementary) | 2 | 2 | 100.0% |
| EC208 · December 2019 (Supplementary) | 20 | 19 | 105.3% |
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
| EC209 · September 2020 (Supplementary) | 28 | 42 | 66.7% |
| EC212 · August 2021 (Supplementary) | 20 | 16 | 125.0% |
| EC212 · December 2019 (Supplementary) | 30 | 30 | 100.0% |
| EC212 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| EC212 · June 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC212 · May 2019 (Regular) | 38 | 36 | 105.6% |
| EC212 · May 2023 (Supplementary) | 38 | 38 | 100.0% |
| EC212 · May 2024 (Supplementary) | 30 | 38 | 78.9% |
| EC212 · September 2020 (Supplementary) | 18 | 38 | 47.4% |
| EC301 · April 2018 (Supplementary) | 16 | 16 | 100.0% |
| EC301 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EC301 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EC301 · December 2019 (Regular) | 18 | 20 | 90.0% |
| EC301 · December 2020 (Regular) | 22 | 22 | 100.0% |
| EC301 · December 2023 (Supplementary) | 15 | 14 | 107.1% |
| EC301 · January 2022 (Supplementary) | 15 | 15 | 100.0% |
| EC301 · January 2023 (Supplementary) | 8 | 8 | 100.0% |
| EC301 · June 2024 (Regular) | 9 | 9 | 100.0% |
| EC301 · May 2019 (Regular) | 4 | 4 | 100.0% |
| EC301 · September 2020 (Supplementary) | 15 | 22 | 68.2% |
| EC302 · April 2018 (Regular) | 11 | 22 | 50.0% |
| EC302 · December 2019 (Supplementary) | 17 | 17 | 100.0% |
| EC302 · January 2024 (Supplementary) | 22 | 21 | 104.8% |
| EC302 · July 2021 (Regular) | 9 | 9 | 100.0% |
| EC302 · May 2019 (Regular) | 6 | 6 | 100.0% |
| EC302 · May 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC302 · May 2023 (Supplementary) | 15 | 14 | 107.1% |
| EC302 · May 2024 (Supplementary) | 12 | 8 | 150.0% |
| EC302 · September 2020 (Supplementary) | 11 | 10 | 110.0% |
| EC303 · April 2018 (Supplementary) | 12 | 12 | 100.0% |
| EC303 · December 2017 (Regular) | 7 | 19 | 36.8% |
| EC303 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EC303 · December 2019 (Regular) | 17 | 16 | 106.2% |
| EC303 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC303 · December 2023 (Supplementary) | 12 | 11 | 109.1% |
| EC303 · January 2023 (Supplementary) | 18 | 18 | 100.0% |
| EC303 · June 2024 (Supplementary) | 11 | 10 | 110.0% |
| EC303 · May 2019 (Supplementary) | 12 | 10 | 120.0% |
| EC303 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EC304 · April 2018 (Regular) | 24 | 24 | 100.0% |
| EC304 · December 2019 (Supplementary) | 5 | 4 | 125.0% |
| EC304 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| EC304 · July 2021 (Regular) | 16 | 16 | 100.0% |
| EC304 · May 2019 (Regular) | 11 | 11 | 100.0% |
| EC304 · May 2022 (Supplementary) | 21 | 22 | 95.5% |
| EC304 · May 2023 (Supplementary) | 11 | 11 | 100.0% |
| EC304 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC304 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EC305 · April 2018 (Supplementary) | 25 | 25 | 100.0% |
| EC305 · December 2017 (Regular) | 18 | 18 | 100.0% |
| EC305 · December 2018 (Regular) | 17 | 17 | 100.0% |
| EC305 · December 2019 (Regular) | 5 | 5 | 100.0% |
| EC305 · December 2020 (Regular) | 20 | 20 | 100.0% |
| EC305 · December 2023 (Supplementary) | 2 | 2 | 100.0% |
| EC305 · January 2022 (Supplementary) | 16 | 15 | 106.7% |
| EC305 · January 2023 (Supplementary) | 25 | 23 | 108.7% |
| EC305 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| EC305 · May 2019 (Supplementary) | 6 | 21 | 28.6% |
| EC305 · September 2020 (Supplementary) | 17 | 17 | 100.0% |
| EC306 · April 2018 (Regular) | 17 | 24 | 70.8% |
| EC306 · December 2019 (Supplementary) | 2 | 2 | 100.0% |
| EC306 · January 2024 (Supplementary) | 21 | 20 | 105.0% |
| EC306 · July 2021 (Regular) | 5 | 5 | 100.0% |
| EC306 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EC306 · May 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC306 · May 2023 (Supplementary) | 14 | 20 | 70.0% |
| EC306 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC306 · September 2020 (Supplementary) | 4 | 3 | 133.3% |
| EC307 · April 2018 (Supplementary) | 23 | 23 | 100.0% |
| EC307 · December 2017 (Regular) | 22 | 22 | 100.0% |
| EC307 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EC307 · December 2019 (Regular) | 12 | 12 | 100.0% |
| EC307 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC307 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| EC307 · January 2022 (Supplementary) | 24 | 23 | 104.3% |
| EC307 · January 2023 (Supplementary) | 20 | 20 | 100.0% |
| EC307 · June 2024 (Supplementary) | 21 | 21 | 100.0% |
| EC307 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| EC307 · September 2020 (Supplementary) | 14 | 14 | 100.0% |
| EC308 · April 2018 (Regular) | 14 | 14 | 100.0% |
| EC308 · December 2019 (Supplementary) | 18 | 18 | 100.0% |
| EC308 · January 2024 (Supplementary) | 21 | 21 | 100.0% |
| EC308 · July 2021 (Regular) | 15 | 14 | 107.1% |
| EC308 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EC308 · May 2022 (Supplementary) | 10 | 10 | 100.0% |
| EC308 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| EC308 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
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
| EC360 · December 2020 (Regular) | 7 | 21 | 33.3% |
| EC360 · January 2022 (Supplementary) | 24 | 24 | 100.0% |
| EC361 · December 2017 (Regular) | 1 | 1 | 100.0% |
| EC361 · December 2018 (Regular) | 7 | 7 | 100.0% |
| EC361 · December 2019 (Regular) | 8 | 8 | 100.0% |
| EC361 · September 2020 (Supplementary) | 16 | 15 | 106.7% |
| EC363 · December 2018 (Regular) | 15 | 15 | 100.0% |
| EC363 · December 2019 (Regular) | 7 | 7 | 100.0% |
| EC363 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EC363 · December 2023 (Supplementary) | 17 | 12 | 141.7% |
| EC363 · January 2022 (Supplementary) | 18 | 18 | 100.0% |
| EC363 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| EC363 · June 2024 (Supplementary) | 18 | 18 | 100.0% |
| EC363 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EC365 · April 2018 (Supplementary) | 21 | 21 | 100.0% |
| EC365 · December 2017 (Regular) | 18 | 17 | 105.9% |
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
| EC370 · December 2019 (Supplementary) | 18 | 18 | 100.0% |
| EC370 · January 2023 (Supplementary) | 23 | 24 | 95.8% |
| EC370 · January 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC370 · July 2021 (Regular) | 8 | 23 | 34.8% |
| EC370 · May 2019 (Regular) | 5 | 5 | 100.0% |
| EC370 · May 2022 (Supplementary) | 9 | 9 | 100.0% |
| EC370 · May 2023 (Supplementary) | 20 | 19 | 105.3% |
| EC370 · May 2024 (Supplementary) | 14 | 14 | 100.0% |
| EC370 · September 2020 (Supplementary) | 19 | 19 | 100.0% |
| EC401 · August 2021 (Supplementary) | 19 | 17 | 111.8% |
| EC401 · December 2018 (Regular) | 12 | 12 | 100.0% |
| EC401 · December 2019 (Regular) | 23 | 23 | 100.0% |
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
| EC403 · June 2022 (Supplementary) | 19 | 19 | 100.0% |
| EC403 · June 2024 (Supplementary) | 13 | 12 | 108.3% |
| EC403 · May 2019 (Supplementary) | 23 | 23 | 100.0% |
| EC403 · September 2020 (Supplementary) | 18 | 18 | 100.0% |
| EC404 · August 2021 (Supplementary) | 14 | 14 | 100.0% |
| EC404 · January 2024 (Supplementary) | 11 | 11 | 100.0% |
| EC404 · June 2023 (Supplementary) | 13 | 11 | 118.2% |
| EC404 · Jvrc 2022 (Regular) | 13 | 13 | 100.0% |
| EC404 · May 2019 (Regular) | 21 | 20 | 105.0% |
| EC404 · October 2019 (Supplementary) | 3 | 3 | 100.0% |
| EC404 · October 2022 (Supplementary) | 21 | 21 | 100.0% |
| EC404 · September 2020 (Supplementary) | 6 | 6 | 100.0% |
| EC405 · August 2021 (Supplementary) | 15 | 15 | 100.0% |
| EC405 · December 2018 (Regular) | 11 | 11 | 100.0% |
| EC405 · December 2019 (Regular) | 7 | 22 | 31.8% |
| EC405 · December 2020 (Regular) | 12 | 12 | 100.0% |
| EC405 · December 2021 (Regular) | 21 | 21 | 100.0% |
| EC405 · December 2023 (Supplementary) | 20 | 17 | 117.6% |
| EC405 · January 2023 (Supplementary) | 22 | 21 | 104.8% |
| EC405 · June 2024 (Supplementary) | 15 | 20 | 75.0% |
| EC405 · Lune 2022 (Supplementary) | 5 | 5 | 100.0% |
| EC405 · May 2019 (Supplementary) | 19 | 16 | 118.8% |
| EC405 · September 2020 (Supplementary) | 6 | 20 | 30.0% |
| EC407 · August 2021 (Supplementary) | 14 | 14 | 100.0% |
| EC407 · December 2018 (Regular) | 6 | 6 | 100.0% |
| EC407 · December 2019 (Regular) | 1 | 1 | 100.0% |
| EC407 · December 2020 (Regular) | 7 | 7 | 100.0% |
| EC407 · December 2021 (Regular) | 10 | 9 | 111.1% |
| EC407 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC407 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| EC407 · June 2022 (Supplementary) | 1 | 1 | 100.0% |
| EC407 · May 2019 (Supplementary) | 21 | 21 | 100.0% |
| EC407 · May 2024 (Supplementary) | 7 | 7 | 100.0% |
| EC407 · September 2020 (Supplementary) | 22 | 18 | 122.2% |
| EC409 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EC409 · December 2019 (Regular) | 14 | 20 | 70.0% |
| EC409 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EC409 · December 2021 (Regular) | 13 | 13 | 100.0% |
| EC409 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC409 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| EC409 · June 2022 (Supplementary) | 8 | 8 | 100.0% |
| EC409 · May 2019 (Supplementary) | 10 | 10 | 100.0% |
| EC409 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| EC409 · September 2020 (Supplementary) | 12 | 21 | 57.1% |
| EC461 · August 2021 (Supplementary) | 18 | 18 | 100.0% |
| EC461 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EC461 · December 2019 (Regular) | 17 | 17 | 100.0% |
| EC461 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EC461 · December 2021 (Regular) | 6 | 6 | 100.0% |
| EC461 · September 2020 (Supplementary) | 12 | 12 | 100.0% |
| EC462 · May 2019 (Regular) | 12 | 18 | 66.7% |
| EC462 · October 2019 (Supplementary) | 14 | 14 | 100.0% |
| EC462 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EC463 · December 2020 (Regular) | 4 | 4 | 100.0% |
| EC467 · December 2020 (Regular) | 12 | 12 | 100.0% |
| EC468 · January 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC468 · June 2022 (Regular) | 9 | 9 | 100.0% |
| EC468 · June 2023 (Supplementary) | 7 | 7 | 100.0% |
| EC468 · May 2019 (Regular) | 7 | 7 | 100.0% |
| EC468 · October 2019 (Supplementary) | 16 | 15 | 106.7% |
| EC468 · October 2022 (Supplementary) | 22 | 22 | 100.0% |
| EC469 · August 2021 (Supplementary) | 4 | 4 | 100.0% |
| EC469 · December 2018 (Regular) | 7 | 14 | 50.0% |
| EC469 · December 2019 (Regular) | 14 | 18 | 77.8% |
| EC469 · December 2020 (Regular) | 6 | 6 | 100.0% |
| EC469 · December 2021 (Regular) | 1 | 1 | 100.0% |
| EC469 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| EC469 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| EC469 · June 2022 (Supplementary) | 12 | 12 | 100.0% |
| EC469 · May 2019 (Supplementary) | 21 | 21 | 100.0% |
| EC469 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| EC469 · September 2020 (Supplementary) | 4 | 4 | 100.0% |
| EC482 · May 2019 (Regular) | 60 | 90 | 66.7% |
| EC482 · September 2020 (Supplementary) | 90 | 90 | 100.0% |
| ECT201 · December 2020 (Regular) | 60 | 60 | 100.0% |
| ECT201 · December 2021 (Regular) | 24 | 24 | 100.0% |
| ECT201 · December 2022 (Regular) | 32 | 32 | 100.0% |
| ECT201 · December 2023 (Supplementary) | 34 | 28 | 121.4% |
| ECT201 · December 2025 (Supplementary) | 40 | 40 | 100.0% |
| ECT201 · June 2026 (Supplementary) | 28 | 28 | 100.0% |
| ECT201 · May 2025 (Regular) | 66 | 66 | 100.0% |
| ECT201 · November 2024 (Regular) | 26 | 24 | 108.3% |
| ECT202 · April 2025 (Regular) | 30 | 30 | 100.0% |
| ECT202 · January 2024 (Supplementary) | 30 | 29 | 103.4% |
| ECT202 · January 2026 (Supplementary) | 23 | 23 | 100.0% |
| ECT202 · July 2021 (Regular) | 30 | 30 | 100.0% |
| ECT202 · June 2022 (Regular) | 15 | 15 | 100.0% |
| ECT202 · June 2023 (Regular) | 17 | 17 | 100.0% |
| ECT202 · June 2023 (Supplementary) | 11 | 25 | 44.0% |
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
| ECT204 · January 2024 (Supplementary) | 28 | 28 | 100.0% |
| ECT204 · July 2021 (Regular) | 15 | 15 | 100.0% |
| ECT204 · June 2022 (Regular) | 35 | 35 | 100.0% |
| ECT204 · June 2023 (Regular) | 25 | 25 | 100.0% |
| ECT204 · June 2023 (Supplementary) | 24 | 30 | 80.0% |
| ECT204 · May 2024 (Regular) | 25 | 25 | 100.0% |
| ECT204 · May 2026 (Supplementary) | 10 | 9 | 111.1% |
| ECT205 · December 2020 (Regular) | 18 | 16 | 112.5% |
| ECT205 · December 2021 (Regular) | 22 | 22 | 100.0% |
| ECT205 · December 2022 (Regular) | 40 | 40 | 100.0% |
| ECT205 · December 2023 (Regular) | 42 | 40 | 105.0% |
| ECT205 · December 2023 (Supplementary) | 42 | 42 | 100.0% |
| ECT205 · December 2025 (Supplementary) | 54 | 54 | 100.0% |
| ECT205 · May 2025 (Regular) | 34 | 34 | 100.0% |
| ECT205 · November 2024 (Regular) | 26 | 24 | 108.3% |
| ECT206 · April 2025 (Regular) | 30 | 30 | 100.0% |
| ECT206 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| ECT206 · January 2024 (Supplementary) | 11 | 30 | 36.7% |
| ECT206 · July 2021 (Regular) | 26 | 26 | 100.0% |
| ECT206 · June 2022 (Regular) | 26 | 26 | 100.0% |
| ECT206 · June 2023 (Regular) | 18 | 18 | 100.0% |
| ECT206 · June 2023 (Supplementary) | 21 | 30 | 70.0% |
| ECT206 · May 2024 (Regular) | 8 | 8 | 100.0% |
| ECT206 · May 2026 (Supplementary) | 30 | 30 | 100.0% |
| ECT281 · December 2020 (Regular) | 21 | 30 | 70.0% |
| ECT282 · July 2021 (Regular) | 6 | 30 | 20.0% |
| ECT283 · December 2021 (Regular) | 12 | 11 | 109.1% |
| ECT284 · June 2022 (Regular) | 22 | 25 | 88.0% |
| ECT292 · July 2021 (Regular) | 18 | 18 | 100.0% |
| ECT292 · June 2022 (Regular) | 24 | 29 | 82.8% |
| ECT292 · May 2025 (Regular) | 27 | 27 | 100.0% |
| ECT294 · June 2024 (Regular) | 9 | 11 | 81.8% |
| ECT301 · December 2021 (Regular) | 16 | 16 | 100.0% |
| ECT301 · December 2022 (Regular) | 24 | 23 | 104.3% |
| ECT301 · December 2023 (Regular) | 15 | 15 | 100.0% |
| ECT301 · June 2024 (Supplementary) | 25 | 24 | 104.2% |
| ECT301 · June 2026 (Supplementary) | 25 | 25 | 100.0% |
| ECT301 · May 2025 (Supplementary) | 28 | 28 | 100.0% |
| ECT301 · November 2024 (Regular) | 26 | 26 | 100.0% |
| ECT301 · November 2025 (Regular) | 29 | 29 | 100.0% |
| ECT302 · December 2025 (Supplementary) | 25 | 24 | 104.2% |
| ECT302 · January 2024 (Supplementary) | 26 | 26 | 100.0% |
| ECT302 · June 2022 (Regular) | 25 | 25 | 100.0% |
| ECT302 · June 2023 (Regular) | 29 | 29 | 100.0% |
| ECT302 · May 2023 (Supplementary) | 28 | 30 | 93.3% |
| ECT302 · May 2024 (Regular) | 23 | 23 | 100.0% |
| ECT303 · Dec 2022 (Regular) | 28 | 26 | 107.7% |
| ECT303 · December 2021 (Regular) | 10 | 29 | 34.5% |
| ECT303 · December 2023 (Regular) | 27 | 27 | 100.0% |
| ECT303 · June 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT303 · June 2026 (Supplementary) | 33 | 31 | 106.5% |
| ECT303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| ECT303 · November 2024 (Regular) | 28 | 27 | 103.7% |
| ECT303 · November 2025 (Regular) | 21 | 21 | 100.0% |
| ECT304 · December 2025 (Supplementary) | 29 | 29 | 100.0% |
| ECT304 · January 2024 (Supplementary) | 26 | 25 | 104.0% |
| ECT304 · June 2022 (Regular) | 17 | 16 | 106.2% |
| ECT304 · June 2023 (Regular) | 27 | 28 | 96.4% |
| ECT304 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| ECT304 · May 2024 (Regular) | 26 | 26 | 100.0% |
| ECT305 · December 2021 (Regular) | 40 | 50 | 80.0% |
| ECT305 · December 2022 (Regular) | 48 | 48 | 100.0% |
| ECT305 · December 2023 (Regular) | 26 | 26 | 100.0% |
| ECT305 · June 2026 (Supplementary) | 46 | 40 | 115.0% |
| ECT305 · May 2025 (Regular) | 42 | 42 | 100.0% |
| ECT305 · November 2024 (Regular) | 22 | 22 | 100.0% |
| ECT305 · November 2025 (Regular) | 60 | 58 | 103.4% |
| ECT306 · April 2025 (Regular) | 29 | 29 | 100.0% |
| ECT306 · December 2025 (Supplementary) | 30 | 30 | 100.0% |
| ECT306 · January 2024 (Supplementary) | 33 | 25 | 132.0% |
| ECT306 · June 2022 (Regular) | 25 | 25 | 100.0% |
| ECT306 · June 2023 (Regular) | 23 | 23 | 100.0% |
| ECT306 · May 2023 (Supplementary) | 33 | 28 | 117.9% |
| ECT306 · May 2024 (Regular) | 21 | 21 | 100.0% |
| ECT307 · December 2021 (Regular) | 16 | 16 | 100.0% |
| ECT307 · December 2022 (Regular) | 25 | 25 | 100.0% |
| ECT307 · December 2023 (Regular) | 14 | 13 | 107.7% |
| ECT307 · June 2026 (Supplementary) | 19 | 19 | 100.0% |
| ECT307 · May 2025 (Supplementary) | 23 | 23 | 100.0% |
| ECT307 · November 2024 (Regular) | 10 | 10 | 100.0% |
| ECT307 · November 2025 (Regular) | 9 | 9 | 100.0% |
| ECT312 · April 2025 (Regular) | 32 | 30 | 106.7% |
| ECT312 · Decembe 1202 (Supplementary) | 14 | 13 | 107.7% |
| ECT322 · April 2025 (Regular) | 29 | 29 | 100.0% |
| ECT322 · December 2025 (Supplementary) | 20 | 20 | 100.0% |
| ECT322 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ECT322 · June 2022 (Regular) | 22 | 21 | 104.8% |
| ECT322 · June 2023 (Regular) | 21 | 21 | 100.0% |
| ECT322 · May 2023 (Supplementary) | 14 | 13 | 107.7% |
| ECT342 · April 2026 (Regular) | 10 | 10 | 100.0% |
| ECT352 · April 2025 (Regular) | 30 | 30 | 100.0% |
| ECT352 · December 2025 (Supplementary) | 20 | 20 | 100.0% |
| ECT352 · January 2024 (Supplementary) | 22 | 22 | 100.0% |
| ECT352 · June 2022 (Regular) | 21 | 30 | 70.0% |
| ECT352 · June 2023 (Regular) | 24 | 23 | 104.3% |
| ECT352 · May 2023 (Supplementary) | 19 | 18 | 105.6% |
| ECT352 · May 2024 (Regular) | 27 | 27 | 100.0% |
| ECT393 · December 2022 (Regular) | 24 | 27 | 88.9% |
| ECT401 · April 2025 (Supplementary) | 26 | 25 | 104.0% |
| ECT401 · December 2022 (Regular) | 26 | 26 | 100.0% |
| ECT401 · December 2023 (Regular) | 25 | 25 | 100.0% |
| ECT401 · May 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT401 · May 2026 (Supplementary) | 21 | 18 | 116.7% |
| ECT401 · November 2024 (Regular) | 25 | 25 | 100.0% |
| ECT401 · November 2025 (Regular) | 29 | 30 | 96.7% |
| ECT402 · August 2024 (Supplementary) | 25 | 25 | 100.0% |
| ECT402 · June 2023 (Regular) | 13 | 13 | 100.0% |
| ECT402 · May 2024 (Regular) | 22 | 22 | 100.0% |
| ECT402 · October 2023 (Supplementary) | 17 | 17 | 100.0% |
| ECT402 · September 2026 (Supplementary) | 24 | 24 | 100.0% |
| ECT413 · December 2023 (Regular) | 24 | 23 | 104.3% |
| ECT413 · May 2024 (Supplementary) | 30 | 28 | 107.1% |
| ECT413 · November 2024 (Regular) | 26 | 26 | 100.0% |
| ECT414 · August 2024 (Supplementary) | 30 | 30 | 100.0% |
| ECT414 · May 2024 (Regular) | 19 | 20 | 95.0% |
| ECT414 · September 2026 (Supplementary) | 23 | 22 | 104.5% |
| ECT423 · Decembet 2022 (Regular) | 22 | 23 | 95.7% |
| ECT434 · June 2023 (Regular) | 13 | 13 | 100.0% |
| ECT434 · October 2023 (Supplementary) | 20 | 20 | 100.0% |
| ECT443 · April 2025 (Supplementary) | 30 | 29 | 103.4% |
| ECT443 · May 2026 (Supplementary) | 26 | 25 | 104.0% |
| ECT443 · November 2024 (Regular) | 24 | 24 | 100.0% |
| ECT456 · April 2026 (Regular) | 16 | 16 | 100.0% |
| ECT456 · June 2023 (Regular) | 15 | 15 | 100.0% |
| ECT456 · May 2024 (Regular) | 10 | 20 | 50.0% |
| ECT456 · October 2023 (Supplementary) | 21 | 21 | 100.0% |
| ECT456 · September 2025 (Supplementary) | 4 | 4 | 100.0% |
| ECT456 · September 2026 (Supplementary) | 20 | 19 | 105.3% |
| ECT458 · May 2024 (Regular) | 23 | 22 | 104.5% |
| ECT468 · April 2026 (Regular) | 24 | 24 | 100.0% |
| ECT468 · August 2024 (Supplementary) | 30 | 29 | 103.4% |
| ECT468 · June 2023 (Regular) | 24 | 24 | 100.0% |
| ECT468 · May 2024 (Regular) | 22 | 30 | 73.3% |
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
| EE203 · December 2019 (Regular) | 14 | 20 | 70.0% |
| EE203 · December 2020 (Supplementary) | 18 | 18 | 100.0% |
| EE203 · December 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE203 · December 2023 (Supplementary) | 15 | 15 | 100.0% |
| EE203 · January 2022 (Supplementary) | 27 | 27 | 100.0% |
| EE203 · May 2019 (Supplementary) | 22 | 23 | 95.7% |
| EE203 · September 2020 (Supplementary) | 25 | 25 | 100.0% |
| EE204 · April 2018 (Regular) | 14 | 13 | 107.7% |
| EE204 · August 2021 (Supplementary) | 23 | 22 | 104.5% |
| EE204 · December 2018 (Supplementary) | 17 | 16 | 106.2% |
| EE204 · December 2019 (Supplementary) | 20 | 20 | 100.0% |
| EE204 · June 2022 (Supplementary) | 8 | 8 | 100.0% |
| EE204 · September 2020 (Supplementary) | 17 | 16 | 106.2% |
| EE205 · April 2018 (Supplementary) | 16 | 20 | 80.0% |
| EE205 · December 2017 (Regular) | 7 | 7 | 100.0% |
| EE205 · December 2018 (Regular) | 14 | 14 | 100.0% |
| EE205 · December 2019 (Regular) | 12 | 11 | 109.1% |
| EE205 · December 2020 (Supplementary) | 18 | 17 | 105.9% |
| EE205 · December 2022 (Supplementary) | 19 | 19 | 100.0% |
| EE205 · December 2023 (Supplementary) | 16 | 16 | 100.0% |
| EE205 · January 2022 (Supplementary) | 21 | 21 | 100.0% |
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
| EE207 · December 2019 (Regular) | 8 | 27 | 29.6% |
| EE207 · December 2020 (Supplementary) | 19 | 18 | 105.6% |
| EE207 · December 2022 (Supplementary) | 19 | 18 | 105.6% |
| EE207 · December 2023 (Supplementary) | 20 | 20 | 100.0% |
| EE207 · January 2022 (Supplementary) | 14 | 12 | 116.7% |
| EE207 · June 2024 (Supplementary) | 24 | 25 | 96.0% |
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
| EE209 · December 2019 (Regular) | 18 | 38 | 47.4% |
| EE209 · December 2022 (Supplementary) | 38 | 34 | 111.8% |
| EE209 · December 2023 (Supplementary) | 32 | 40 | 80.0% |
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
| EE302 · May 2019 (Regular) | 8 | 6 | 133.3% |
| EE302 · May 2022 (Supplementary) | 24 | 23 | 104.3% |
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
| EE308 · September 2020 (Supplementary) | 26 | 26 | 100.0% |
| EE309 · April 2018 (Supplementary) | 16 | 15 | 106.7% |
| EE309 · December 2017 (Regular) | 15 | 15 | 100.0% |
| EE309 · December 2018 (Regular) | 10 | 10 | 100.0% |
| EE309 · December 2019 (Regular) | 14 | 14 | 100.0% |
| EE309 · December 2020 (Regular) | 16 | 16 | 100.0% |
| EE309 · December 2023 (Supplementary) | 15 | 14 | 107.1% |
| EE309 · January 2022 (Supplementary) | 12 | 11 | 109.1% |
| EE309 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| EE309 · May 2019 (Supplementary) | 12 | 12 | 100.0% |
| EE309 · September 2020 (Supplementary) | 26 | 26 | 100.0% |
| EE311 · April 2018 (Supplementary) | 64 | 64 | 100.0% |
| EE311 · December 2017 (Regular) | 44 | 42 | 104.8% |
| EE311 · December 2018 (Regular) | 38 | 38 | 100.0% |
| EE311 · December 2019 (Regular) | 8 | 8 | 100.0% |
| EE311 · December 2020 (Regular) | 54 | 54 | 100.0% |
| EE311 · December 2023 (Supplementary) | 48 | 48 | 100.0% |
| EE311 · January 2022 (Supplementary) | 6 | 6 | 100.0% |
| EE311 · January 2023 (Supplementary) | 16 | 16 | 100.0% |
| EE311 · June 2024 (Supplementary) | 30 | 30 | 100.0% |
| EE311 · May 2019 (Supplementary) | 60 | 60 | 100.0% |
| EE311 · September 2020 (Supplementary) | 36 | 70 | 51.4% |
| EE352 · December 2019 (Regular) | 9 | 9 | 100.0% |
| EE352 · July 2021 (Regular) | 38 | 38 | 100.0% |
| EE352 · May 2019 (Regular) | 49 | 49 | 100.0% |
| EE365 · December 2018 (Regular) | 19 | 17 | 111.8% |
| EE365 · September 2020 (Supplementary) | 20 | 19 | 105.3% |
| EE366 · April 2018 (Regular) | 19 | 19 | 100.0% |
| EE366 · December 2019 (Supplementary) | 25 | 23 | 108.7% |
| EE366 · July 2021 (Regular) | 22 | 22 | 100.0% |
| EE366 · June 2020 (Regular) | 18 | 18 | 100.0% |
| EE366 · May 2019 (Regular) | 13 | 13 | 100.0% |
| EE366 · May 2022 (Supplementary) | 20 | 20 | 100.0% |
| EE366 · September 2020 (Supplementary) | 10 | 10 | 100.0% |
| EE367 · April 2018 (Supplementary) | 23 | 23 | 100.0% |
| EE367 · December 2017 (Regular) | 14 | 14 | 100.0% |
| EE367 · December 2018 (Regular) | 16 | 16 | 100.0% |
| EE367 · December 2020 (Regular) | 20 | 20 | 100.0% |
| EE367 · January 2022 (Supplementary) | 21 | 21 | 100.0% |
| EE367 · January 2023 (Supplementary) | 20 | 20 | 100.0% |
| EE367 · May 2019 (Supplementary) | 10 | 9 | 111.1% |
| EE367 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE369 · December 2017 (Regular) | 17 | 24 | 70.8% |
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
| EE372 · September 2020 (Supplementary) | 44 | 44 | 100.0% |
| EE401 · August 2021 (Supplementary) | 22 | 21 | 104.8% |
| EE401 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EE401 · December 2019 (Regular) | 21 | 21 | 100.0% |
| EE401 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EE401 · December 2021 (Regular) | 15 | 15 | 100.0% |
| EE401 · December 2023 (Supplementary) | 17 | 17 | 100.0% |
| EE401 · January 2023 (Supplementary) | 22 | 22 | 100.0% |
| EE401 · June 2022 (Supplementary) | 22 | 21 | 104.8% |
| EE401 · June 2024 (Supplementary) | 14 | 12 | 116.7% |
| EE401 · May 2019 (Supplementary) | 26 | 26 | 100.0% |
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
| EE403 · September 2020 (Supplementary) | 21 | 21 | 100.0% |
| EE404 · August 2021 (Supplementary) | 8 | 24 | 33.3% |
| EE404 · January 2024 (Supplementary) | 19 | 18 | 105.6% |
| EE404 · June 2022 (Regular) | 16 | 14 | 114.3% |
| EE404 · June 2023 (Supplementary) | 22 | 19 | 115.8% |
| EE404 · May 2019 (Regular) | 18 | 18 | 100.0% |
| EE404 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| EE404 · October 2019 (Supplementary) | 16 | 16 | 100.0% |
| EE404 · October 2022 (Supplementary) | 8 | 8 | 100.0% |
| EE404 · September 2020 (Supplementary) | 8 | 26 | 30.8% |
| EE405 · August 2021 (Supplementary) | 13 | 13 | 100.0% |
| EE405 · December 2018 (Regular) | 14 | 13 | 107.7% |
| EE405 · December 2019 (Regular) | 18 | 23 | 78.3% |
| EE405 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EE405 · December 2021 (Regular) | 10 | 10 | 100.0% |
| EE405 · January 2023 (Supplementary) | 8 | 8 | 100.0% |
| EE405 · June 2022 (Supplementary) | 23 | 22 | 104.5% |
| EE405 · May 2019 (Supplementary) | 25 | 25 | 100.0% |
| EE405 · September 2020 (Supplementary) | 15 | 14 | 107.1% |
| EE407 · August 2021 (Supplementary) | 15 | 14 | 107.1% |
| EE407 · December 2018 (Regular) | 16 | 16 | 100.0% |
| EE407 · December 2019 (Regular) | 17 | 17 | 100.0% |
| EE407 · December 2020 (Regular) | 19 | 19 | 100.0% |
| EE407 · December 2021 (Regular) | 16 | 20 | 80.0% |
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
| EE409 · May 2024 (Supplementary) | 26 | 26 | 100.0% |
| EE409 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| EE465 · December 2018 (Regular) | 18 | 18 | 100.0% |
| EE465 · December 2019 (Regular) | 8 | 7 | 114.3% |
| EE465 · December 2020 (Regular) | 17 | 17 | 100.0% |
| EE465 · December 2021 (Regular) | 9 | 8 | 112.5% |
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
| EE469 · June 2022 (Supplementary) | 23 | 23 | 100.0% |
| EE469 · September 2020 (Supplementary) | 18 | 17 | 105.9% |
| EE474 · August 2021 (Supplementary) | 23 | 23 | 100.0% |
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
| EET202 · December 2025 (Supplementary) | 33 | 33 | 100.0% |
| EET202 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| EET202 · July 2021 (Regular) | 24 | 24 | 100.0% |
| EET202 · June 2022 (Regular) | 27 | 27 | 100.0% |
| EET202 · June 2023 (Regular) | 17 | 17 | 100.0% |
| EET202 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| EET202 · May 2024 (Regular) | 12 | 12 | 100.0% |
| EET202 · May 2026 (Supplementary) | 27 | 26 | 103.8% |
| EET203 · December 2020 (Regular) | 11 | 11 | 100.0% |
| EET203 · December 2021 (Regular) | 10 | 9 | 111.1% |
| EET203 · December 2022 (Regular) | 27 | 30 | 90.0% |
| EET203 · December 2023 (Regular) | 16 | 16 | 100.0% |
| EET203 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| EET203 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| EET203 · May 2025 (Regular) | 29 | 29 | 100.0% |
| EET203 · November 2024 (Regular) | 9 | 9 | 100.0% |
| EET204 · April 2025 (Regular) | 28 | 27 | 103.7% |
| EET204 · January 2024 (Supplementary) | 28 | 27 | 103.7% |
| EET204 · January 2026 (Supplementary) | 22 | 22 | 100.0% |
| EET204 · July 2021 (Regular) | 23 | 23 | 100.0% |
| EET204 · June 2022 (Regular) | 27 | 27 | 100.0% |
| EET204 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET204 · June 2023 (Supplementary) | 22 | 20 | 110.0% |
| EET204 · May 2024 (Regular) | 11 | 11 | 100.0% |
| EET205 · December 2020 (Regular) | 14 | 14 | 100.0% |
| EET205 · December 2021 (Regular) | 27 | 27 | 100.0% |
| EET205 · December 2022 (Regular) | 20 | 30 | 66.7% |
| EET205 · December 2023 (Regular) | 12 | 12 | 100.0% |
| EET205 · December 2023 (Supplementary) | 16 | 16 | 100.0% |
| EET205 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| EET205 · June 2026 (Supplementary) | 27 | 25 | 108.0% |
| EET205 · May 2025 (Regular) | 11 | 29 | 37.9% |
| EET205 · November 2024 (Regular) | 12 | 12 | 100.0% |
| EET206 · April 2025 (Regular) | 10 | 10 | 100.0% |
| EET206 · December 2025 (Supplementary) | 30 | 27 | 111.1% |
| EET206 · January 2024 (Supplementary) | 23 | 22 | 104.5% |
| EET206 · July 2021 (Regular) | 11 | 10 | 110.0% |
| EET206 · June 2022 (Regular) | 17 | 16 | 106.2% |
| EET206 · June 2023 (Regular) | 10 | 27 | 37.0% |
| EET206 · June 2023 (Supplementary) | 20 | 29 | 69.0% |
| EET206 · May 2024 (Regular) | 14 | 14 | 100.0% |
| EET206 · May 2026 (Supplementary) | 25 | 24 | 104.2% |
| EET283 · December 2020 (Regular) | 10 | 11 | 90.9% |
| EET283 · December 2021 (Regular) | 24 | 27 | 88.9% |
| EET284 · July 2021 (Regular) | 26 | 25 | 104.0% |
| EET284 · June 2022 (Regular) | 23 | 23 | 100.0% |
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
| EET302 · May 2024 (Regular) | 25 | 28 | 89.3% |
| EET303 · December 2021 (Regular) | 24 | 29 | 82.8% |
| EET303 · December 2022 (Regular) | 24 | 24 | 100.0% |
| EET303 · Decemqer 2023 (Regular) | 10 | 10 | 100.0% |
| EET303 · June 2024 (Supplementary) | 22 | 22 | 100.0% |
| EET303 · June 2026 (Supplementary) | 25 | 25 | 100.0% |
| EET303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| EET303 · November 2024 (Regular) | 20 | 20 | 100.0% |
| EET303 · November 2025 (Regular) | 29 | 29 | 100.0% |
| EET304 · December 2025 (Supplementary) | 28 | 29 | 96.6% |
| EET304 · Jarnary 2024 (Supplementary) | 22 | 28 | 78.6% |
| EET304 · June 2022 (Regular) | 18 | 16 | 112.5% |
| EET304 · June 2023 (Regular) | 38 | 38 | 100.0% |
| EET304 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| EET304 · May 2024 (Regular) | 23 | 22 | 104.5% |
| EET305 · December 2021 (Regular) | 23 | 23 | 100.0% |
| EET305 · December 2022 (Regular) | 23 | 23 | 100.0% |
| EET305 · December 2023 (Regular) | 24 | 24 | 100.0% |
| EET305 · June 2026 (Supplementary) | 24 | 24 | 100.0% |
| EET305 · May 2025 (Regular) | 30 | 30 | 100.0% |
| EET305 · November 2024 (Regular) | 14 | 14 | 100.0% |
| EET305 · November 2025 (Regular) | 15 | 15 | 100.0% |
| EET306 · April 2025 (Regular) | 30 | 30 | 100.0% |
| EET306 · December 2025 (Supplementary) | 21 | 21 | 100.0% |
| EET306 · January 2024 (Supplementary) | 20 | 19 | 105.3% |
| EET306 · June 2022 (Regular) | 17 | 17 | 100.0% |
| EET306 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET306 · May 2023 (Supplementary) | 18 | 18 | 100.0% |
| EET306 · May 2024 (Regular) | 21 | 21 | 100.0% |
| EET307 · December 2021 (Regular) | 26 | 28 | 92.9% |
| EET307 · December 2022 (Regular) | 17 | 30 | 56.7% |
| EET307 · December 2023 (Regular) | 20 | 20 | 100.0% |
| EET307 · June 2026 (Supplementary) | 27 | 22 | 122.7% |
| EET307 · May 2025 (Supplementary) | 27 | 26 | 103.8% |
| EET307 · November 2024 (Regular) | 24 | 27 | 88.9% |
| EET312 · April 2025 (Regular) | 30 | 30 | 100.0% |
| EET312 · December 2025 (Supplementary) | 20 | 18 | 111.1% |
| EET312 · June 2022 (Regular) | 23 | 21 | 109.5% |
| EET312 · June 2023 (Regular) | 22 | 22 | 100.0% |
| EET312 · May 2023 (Supplementary) | 27 | 28 | 96.4% |
| EET312 · May 2024 (Regular) | 16 | 13 | 123.1% |
| EET322 · April 2025 (Regular) | 30 | 30 | 100.0% |
| EET322 · December 2025 (Supplementary) | 30 | 30 | 100.0% |
| EET322 · June 2023 (Regular) | 23 | 23 | 100.0% |
| EET352 · April 2026 (Regular) | 13 | 12 | 108.3% |
| EET396 · June 2022 (Regular) | 22 | 22 | 100.0% |
| EET401 · April 2025 (Supplementary) | 21 | 20 | 105.0% |
| EET401 · December 2022 (Regular) | 22 | 22 | 100.0% |
| EET401 · December 2023 (Regular) | 26 | 30 | 86.7% |
| EET401 · May 2023 (Supplementary) | 27 | 27 | 100.0% |
| EET401 · May 2024 (Supplementary) | 18 | 18 | 100.0% |
| EET401 · May 2026 (Supplementary) | 28 | 27 | 103.7% |
| EET401 · November 2024 (Regular) | 18 | 18 | 100.0% |
| EET401 · November 2025 (Regular) | 33 | 33 | 100.0% |
| EET402 · June 2023 (Regular) | 28 | 30 | 93.3% |
| EET402 · May 2024 (Regular) | 27 | 27 | 100.0% |
| EET402 · September 2025 (Supplementary) | 20 | 19 | 105.3% |
| EET402 · September 2026 (Supplementary) | 21 | 20 | 105.0% |
| EET413 · December 2022 (Regular) | 21 | 27 | 77.8% |
| EET413 · December 2023 (Regular) | 21 | 20 | 105.0% |
| EET413 · May 2023 (Supplementary) | 14 | 14 | 100.0% |
| EET413 · May 2024 (Supplementary) | 28 | 31 | 90.3% |
| EET418 · August 2024 (Supplementary) | 25 | 22 | 113.6% |
| EET418 · June 2023 (Regular) | 18 | 18 | 100.0% |
| EET418 · May 2024 (Regular) | 21 | 21 | 100.0% |
| EET418042502 · September 2026 (Supplementary) | 23 | 30 | 76.7% |
| EET424 · June 2023 (Regular) | 28 | 30 | 93.3% |
| EET424 · May 2024 (Regular) | 30 | 28 | 107.1% |
| EET424 · October 2023 (Supplementary) | 30 | 30 | 100.0% |
| EET424 · September 2026 (Supplementary) | 21 | 19 | 110.5% |
| EET425 · September 2025 (Supplementary) | 24 | 24 | 100.0% |
| EET426 · June 2023 (Regular) | 26 | 27 | 96.3% |
| EET426 · May 2024 (Regular) | 27 | 27 | 100.0% |
| EET426 · September 2025 (Supplementary) | 20 | 19 | 105.3% |
| EET426 · September 2026 (Supplementary) | 12 | 11 | 109.1% |
| EET463 · April 2025 (Supplementary) | 25 | 25 | 100.0% |
| EET463 · December 2023 (Regular) | 18 | 18 | 100.0% |
| EET463 · May 2024 (Supplementary) | 28 | 27 | 103.7% |
| EET463 · May 2026 (Supplementary) | 16 | 30 | 53.3% |
| EET463 · November 2024 (Regular) | 16 | 15 | 106.7% |
| EET463 · November 2025 (Regular) | 30 | 30 | 100.0% |
| EST100 · December 2019 (Regular) | 75 | 75 | 100.0% |
| EST100 · December 2020 (Regular) | 60 | 60 | 100.0% |
| EST100 · December 2021 (Regular) | 45 | 45 | 100.0% |
| EST100 · December 2022 (Regular) | 65 | 55 | 118.2% |
| EST100 · December 2023 (Regular) | 75 | 75 | 100.0% |
| EST100 · June 2022 (Regular) | 65 | 65 | 100.0% |
| EST100 · June 2023 (Regular) | 70 | 70 | 100.0% |
| EST100 · Lujy 2021 (Regular) | 100 | 125 | 80.0% |
| EST100 · May 2024 (Regular) | 60 | 60 | 100.0% |
| EST100 · May 2025 (Regular) | 85 | 85 | 100.0% |
| EST102 · July 2021 (Regular) | 80 | 80 | 100.0% |
| EST102 · June 2022 (Regular) | 84 | 116 | 72.4% |
| EST102 · June 2023 (Regular) | 88 | 116 | 75.9% |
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
| EST130 · December 2020 (Regular) | 90 | 80 | 112.5% |
| EST130 · December 2021 (Regular) | 85 | 85 | 100.0% |
| EST130 · December 2022 (Regular) | 95 | 95 | 100.0% |
| EST130 · December 2023 (Regular) | 55 | 55 | 100.0% |
| EST130 · June 2022 (Regular) | 50 | 50 | 100.0% |
| EST130 · June 2023 (Regular) | 135 | 135 | 100.0% |
| EST130 · May 2024 (Regular) | 65 | 65 | 100.0% |
| EST130 · May 2025 (Regular) | 95 | 95 | 100.0% |
| EST200 · April 2025 (Regular) | 70 | 70 | 100.0% |
| EST200 · December 2020 (Regular) | 133 | 140 | 95.0% |
| EST200 · December 2021 (Regular) | 119 | 140 | 85.0% |
| EST200 · December 2022 (Regular) | 126 | 126 | 100.0% |
| EST200 · December 2023 (Regular) | 105 | 105 | 100.0% |
| EST200 · December 2023 (Supplementary) | 147 | 147 | 100.0% |
| EST200 · December 2025 (Supplementary) | 140 | 140 | 100.0% |
| EST200 · January 2024 (Supplementary) | 140 | 140 | 100.0% |
| EST200 · January 2026 (Supplementary) | 154 | 147 | 104.8% |
| EST200 · July 2021 (Regular) | 105 | 105 | 100.0% |
| EST200 · June 2023 (Regular) | 126 | 140 | 90.0% |
| EST200 · June 2023 (Supplementary) | 140 | 126 | 111.1% |
| EST200 · June 2026 (Supplementary) | 140 | 140 | 100.0% |
| EST200 · May 2024 (Regular) | 70 | 140 | 50.0% |
| EST200 · May 2025 (Supplementary) | 133 | 133 | 100.0% |
| EST200 · November 2024 (Regular) | 119 | 119 | 100.0% |
| GAEST305 · May 2026 (Supplementary) | 8 | 23 | 34.8% |
| GAEST305 · November 2025 (Regular) | 5 | 5 | 100.0% |
| GAMAT101 · December 2024 (Regular) | 10 | 10 | 100.0% |
| GAMAT101 · May 2025 (Regular) | 20 | 20 | 100.0% |
| GAMAT201 · May 2025 (Regular) | 4 | 6 | 66.7% |
| GAMAT301 · May 2026 (Supplementary) | 9 | 9 | 100.0% |
| GAPHT121 · December 2024 (Regular) | 14 | 14 | 100.0% |
| GAPHT121 · May 2025 (Regular) | 46 | 48 | 95.8% |
| GBEST213 · May 2025 (Regular) | 11 | 11 | 100.0% |
| GBPHT121 · December 2024 (Regular) | 7 | 7 | 100.0% |
| GCCYT122 · May 2025 (Regular) | 24 | 24 | 100.0% |
| GCEST103 · December 2024 (Regular) | 10 | 10 | 100.0% |
| GCEST103 · May 2025 (Regular) | 9 | 16 | 56.2% |
| GNEST305 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| GNEST305 · November 2025 (Regular) | 23 | 23 | 100.0% |
| GXCYT122 · December 2024 (Regular) | 14 | 14 | 100.0% |
| GXCYT122 · May 2025 (Regular) | 46 | 46 | 100.0% |
| GXEST203 · May 2025 (Regular) | 16 | 24 | 66.7% |
| GXEST204 · May 2025 (Regular) | 19 | 19 | 100.0% |
| GYMAT101 · December 2024 (Regular) | 10 | 10 | 100.0% |
| GYMAT101 · May 2025 (Regular) | 12 | 12 | 100.0% |
| GYMAT201 · May 2025 (Regular) | 11 | 24 | 45.8% |
| GYMAT301 · May 2026 (Supplementary) | 7 | 6 | 116.7% |
| GZPHT121 · December 2024 (Regular) | 9 | 9 | 100.0% |
| HS200 · April 2018 (Regular) | 115 | 115 | 100.0% |
| HS200 · August 2021 (Supplementary) | 20 | 20 | 100.0% |
| HS200 · December 2017 (Regular) | 35 | 35 | 100.0% |
| HS200 · December 2018 (Regular) | 65 | 60 | 108.3% |
| HS200 · December 2019 (Regular) | 115 | 110 | 104.5% |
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
| HUT200 · April 2025 (Regular) | 84 | 77 | 109.1% |
| HUT200 · December 2020 (Regular) | 42 | 42 | 100.0% |
| HUT200 · December 2021 (Regular) | 105 | 84 | 125.0% |
| HUT200 · December 2022 (Regular) | 77 | 63 | 122.2% |
| HUT200 · December 2023 (Regular) | 84 | 70 | 120.0% |
| HUT200 · December 2023 (Supplementary) | 133 | 126 | 105.6% |
| HUT200 · December 2025 (Supplementary) | 140 | 140 | 100.0% |
| HUT200 · January 2024 (Supplementary) | 98 | 63 | 155.6% |
| HUT200 · July 2021 (Regular) | 70 | 70 | 100.0% |
| HUT200 · June 2022 (Regular) | 112 | 112 | 100.0% |
| HUT200 · June 2023 (Regular) | 84 | 84 | 100.0% |
| HUT200 · June 2023 (Supplementary) | 70 | 63 | 111.1% |
| HUT200 · June 2026 (Supplementary) | 140 | 140 | 100.0% |
| HUT200 · May 2024 (Regular) | 56 | 42 | 133.3% |
| HUT200 · May 2025 (Supplementary) | 140 | 175 | 80.0% |
| HUT200 · November 2024 (Regular) | 56 | 49 | 114.3% |
| HUT300 · April 2025 (Regular) | 116 | 112 | 103.6% |
| HUT300 · December 2021 (Regular) | 104 | 96 | 108.3% |
| HUT300 · December 2022 (Regular) | 108 | 96 | 112.5% |
| HUT300 · December 2023 (Regular) | 100 | 92 | 108.7% |
| HUT300 · December 2025 (Supplementary) | 104 | 100 | 104.0% |
| HUT300 · January 2024 (Supplementary) | 88 | 84 | 104.8% |
| HUT300 · June 2022 (Regular) | 84 | 104 | 80.8% |
| HUT300 · June 2023 (Regular) | 96 | 92 | 104.3% |
| HUT300 · June 2026 (Supplementary) | 76 | 60 | 126.7% |
| HUT300 · May 2023 (Supplementary) | 92 | 84 | 109.5% |
| HUT300 · May 2024 (Regular) | 104 | 108 | 96.3% |
| HUT300 · May 2025 (Regular) | 112 | 108 | 103.7% |
| HUT300 · November 2024 (Regular) | 104 | 112 | 92.9% |
| HUT300 · November 2025 (Regular) | 104 | 104 | 100.0% |
| HUT310 · April 2025 (Regular) | 84 | 84 | 100.0% |
| HUT310 · December 2022 (Regular) | 39 | 36 | 108.3% |
| HUT310 · December 2023 (Regular) | 48 | 48 | 100.0% |
| HUT310 · December 2025 (Supplementary) | 69 | 57 | 121.1% |
| HUT310 · January 2024 (Supplementary) | 33 | 33 | 100.0% |
| HUT310 · June 2022 (Regular) | 63 | 60 | 105.0% |
| HUT310 · June 2023 (Regular) | 54 | 54 | 100.0% |
| HUT310 · June 2026 (Supplementary) | 84 | 51 | 164.7% |
| HUT310 · May 2023 (Supplementary) | 66 | 66 | 100.0% |
| HUT310 · May 2024 (Regular) | 69 | 87 | 79.3% |
| HUT310 · May 2025 (Regular) | 81 | 84 | 96.4% |
| HUT310 · November 2024 (Regular) | 63 | 63 | 100.0% |
| HUT310 · November 2025 (Regular) | 90 | 87 | 103.4% |
| IC302 · July 2021 (Regular) | 13 | 13 | 100.0% |
| IC304 · July 2021 (Regular) | 5 | 5 | 100.0% |
| IC306 · July 2021 (Regular) | 8 | 23 | 34.8% |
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
| IE306 · December 2019 (Supplementary) | 22 | 24 | 91.7% |
| IE306 · December 2021 (Supplementary) | 2 | 2 | 100.0% |
| IE306 · May 2019 (Supplementary) | 9 | 22 | 40.9% |
| IE306 · September 2020 (Supplementary) | 19 | 18 | 105.6% |
| ITT202 · July 2021 (Regular) | 26 | 26 | 100.0% |
| ITT203 · December 2020 (Regular) | 21 | 22 | 95.5% |
| ITT204 · July 2021 (Regular) | 24 | 28 | 85.7% |
| ITT206 · July 2021 (Regular) | 16 | 17 | 94.1% |
| MA101 · December 2018 (Regular) | 18 | 18 | 100.0% |
| MA101 · May 2019 (Regular) | 18 | 18 | 100.0% |
| MA102 · April 2018 (Regular) | 36 | 138 | 26.1% |
| MA102 · July 2018 (Regular) | 90 | 138 | 65.2% |
| MA102 · May 2019 (Regular) | 138 | 138 | 100.0% |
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
| MA204 · December 2018 (Supplementary) | 72 | 72 | 100.0% |
| MA204 · December 2019 (Supplementary) | 84 | 84 | 100.0% |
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
| MAT101 · December 2023 (Regular) | 168 | 160 | 105.0% |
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
| MAT201 · May 2025 (Regular) | 36 | 100 | 36.0% |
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
| MAT203 · November 2024 (Regular) | 44 | 36 | 122.2% |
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
| MAT206 · June 2022 (Regular) | 96 | 120 | 80.0% |
| MAT206 · June 2023 (Regular) | 68 | 120 | 56.7% |
| MAT206 · June 2023 (Supplementary) | 120 | 116 | 103.4% |
| MAT206 · May 2024 (Regular) | 88 | 88 | 100.0% |
| MAT206 · May 2026 (Supplementary) | 116 | 120 | 96.7% |
| MAT208 · July 2021 (Regular) | 13 | 17 | 76.5% |
| MAT236 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| MAT236 · June 2022 (Regular) | 19 | 19 | 100.0% |
| MAT236 · June 2023 (Regular) | 28 | 28 | 100.0% |
| MAT236 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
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
| MCN201 · December 2022 (Regular) | 56 | 52 | 107.7% |
| MCN201 · December 2023 (Regular) | 44 | 44 | 100.0% |
| MCN201 · December 2023 (Supplementary) | 88 | 68 | 129.4% |
| MCN201 · December 2025 (Supplementary) | 84 | 84 | 100.0% |
| MCN201 · June 2026 (Supplementary) | 112 | 112 | 100.0% |
| MCN201 · May 2025 (Supplementary) | 72 | 52 | 138.5% |
| MCN201 · November 2024 (Regular) | 60 | 60 | 100.0% |
| MCN202 · April 2025 (Regular) | 87 | 84 | 103.6% |
| MCN202 · January 2024 (Supplementary) | 81 | 90 | 90.0% |
| MCN202 · January 2026 (Supplementary) | 63 | 60 | 105.0% |
| MCN202 · July 2021 (Regular) | 42 | 39 | 107.7% |
| MCN202 · June 2022 (Regular) | 33 | 27 | 122.2% |
| MCN202 · June 2023 (Regular) | 75 | 78 | 96.2% |
| MCN202 · June 2023 (Supplementary) | 90 | 90 | 100.0% |
| MCN202 · May 2024 (Regular) | 66 | 57 | 115.8% |
| MCN202 · May 2026 (Supplementary) | 27 | 27 | 100.0% |
| MCN301 · Dbeember 2021 (Regular) | 96 | 96 | 100.0% |
| MCN301 · December 2022 (Regular) | 72 | 68 | 105.9% |
| MCN301 · December 2023 (Regular) | 36 | 36 | 100.0% |
| MCN301 · June 2026 (Supplementary) | 48 | 48 | 100.0% |
| MCN301 · May 2025 (Regular) | 112 | 120 | 93.3% |
| MCN301 · November 2024 (Regular) | 48 | 48 | 100.0% |
| MCN401 · April 2025 (Supplementary) | 23 | 23 | 100.0% |
| MCN401 · December 2022 (Regular) | 26 | 29 | 89.7% |
| MCN401 · December 2023 (Regular) | 24 | 28 | 85.7% |
| MCN401 · May 2023 (Supplementary) | 16 | 15 | 106.7% |
| MCN401 · May 2024 (Supplementary) | 24 | 23 | 104.3% |
| MCN401 · May 2026 (Supplementary) | 27 | 26 | 103.8% |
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
| ME201 · December 2018 (Regular) | 13 | 17 | 76.5% |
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
| ME202 · September 2020 (Supplementary) | 19 | 20 | 95.0% |
| ME203 · April 2018 (Supplementary) | 22 | 19 | 115.8% |
| ME203 · December 2017 (Regular) | 23 | 24 | 95.8% |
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
| ME204 · May 2024 (Supplementary) | 12 | 21 | 57.1% |
| ME204 · September 2020 (Supplementary) | 23 | 22 | 104.5% |
| ME205 · April 2018 (Supplementary) | 23 | 23 | 100.0% |
| ME205 · December 2017 (Regular) | 29 | 29 | 100.0% |
| ME205 · December 2018 (Regular) | 17 | 17 | 100.0% |
| ME205 · December 2019 (Regular) | 20 | 20 | 100.0% |
| ME205 · December 2020 (Supplementary) | 20 | 20 | 100.0% |
| ME205 · December 2022 (Supplementary) | 6 | 6 | 100.0% |
| ME205 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| ME205 · May 2019 (Supplementary) | 20 | 26 | 76.9% |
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
| ME220 · April 2018 (Regular) | 40 | 38 | 105.3% |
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
| ME302 · May 2019 (Regular) | 7 | 21 | 33.3% |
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
| ME304 · May 2024 (Supplementary) | 17 | 18 | 94.4% |
| ME304 · September 2020 (Supplementary) | 23 | 20 | 115.0% |
| ME305 · April 2018 (Supplementary) | 10 | 10 | 100.0% |
| ME305 · December 2017 (Regular) | 13 | 13 | 100.0% |
| ME305 · December 2018 (Regular) | 11 | 11 | 100.0% |
| ME305 · December 2019 (Regular) | 4 | 4 | 100.0% |
| ME305 · December 2020 (Regular) | 12 | 12 | 100.0% |
| ME305 · December 2023 (Supplementary) | 8 | 23 | 34.8% |
| ME305 · January 2022 (Supplementary) | 5 | 5 | 100.0% |
| ME305 · January 2023 (Supplementary) | 6 | 6 | 100.0% |
| ME305 · May 2019 (Supplementary) | 11 | 10 | 110.0% |
| ME305 · September 2020 (Supplementary) | 17 | 23 | 73.9% |
| ME306 · April 2018 (Regular) | 11 | 11 | 100.0% |
| ME306 · December 2019 (Supplementary) | 6 | 6 | 100.0% |
| ME306 · July 2021 (Regular) | 9 | 9 | 100.0% |
| ME306 · May 2019 (Regular) | 5 | 5 | 100.0% |
| ME306 · May 2022 (Supplementary) | 13 | 13 | 100.0% |
| ME306 · May 2023 (Supplementary) | 5 | 5 | 100.0% |
| ME306 · September 2020 (Supplementary) | 7 | 20 | 35.0% |
| ME308 · April 2018 (Regular) | 18 | 18 | 100.0% |
| ME308 · December 2019 (Supplementary) | 21 | 20 | 105.0% |
| ME308 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| ME308 · July 2021 (Regular) | 29 | 28 | 103.6% |
| ME308 · May 2019 (Regular) | 30 | 27 | 111.1% |
| ME308 · May 2022 (Supplementary) | 21 | 19 | 110.5% |
| ME308 · May 2023 (Supplementary) | 10 | 9 | 111.1% |
| ME308 · September 2020 (Supplementary) | 15 | 15 | 100.0% |
| ME312 · April 2018 (Regular) | 6 | 6 | 100.0% |
| ME312 · December 2019 (Supplementary) | 12 | 12 | 100.0% |
| ME312 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| ME312 · July 2021 (Regular) | 26 | 25 | 104.0% |
| ME312 · May 2019 (Regular) | 28 | 28 | 100.0% |
| ME312 · May 2022 (Supplementary) | 17 | 16 | 106.2% |
| ME312 · May 2023 (Supplementary) | 13 | 13 | 100.0% |
| ME312 · September 2020 (Supplementary) | 25 | 25 | 100.0% |
| ME352 · July 2021 (Regular) | 40 | 48 | 83.3% |
| ME352 · May 2019 (Regular) | 40 | 72 | 55.6% |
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
| ME369 · December 2018 (Regular) | 12 | 38 | 31.6% |
| ME369 · December 2019 (Regular) | 2 | 2 | 100.0% |
| ME369 · December 2020 (Regular) | 1 | 1 | 100.0% |
| ME369 · January 2022 (Supplementary) | 31 | 28 | 110.7% |
| ME369 · May 2019 (Supplementary) | 10 | 36 | 27.8% |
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
| ME401 · December 2019 (Regular) | 16 | 20 | 80.0% |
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
| ME402 · May 2019 (Regular) | 5 | 18 | 27.8% |
| ME402 · May 2024 (Supplementary) | 13 | 12 | 108.3% |
| ME402 · October 2019 (Supplementary) | 4 | 4 | 100.0% |
| ME402 · October 2022 (Supplementary) | 12 | 12 | 100.0% |
| ME402 · September 2020 (Supplementary) | 6 | 13 | 46.2% |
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
| ME405 · December 2019 (Regular) | 27 | 27 | 100.0% |
| ME405 · December 2020 (Regular) | 22 | 22 | 100.0% |
| ME405 · December 2021 (Regular) | 17 | 16 | 106.2% |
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
| ME407 · May 2019 (Supplementary) | 10 | 37 | 27.0% |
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
| MET201 · December 2023 (Regular) | 27 | 28 | 96.4% |
| MET201 · December 2023 (Supplementary) | 21 | 18 | 116.7% |
| MET201 · December 2025 (Supplementary) | 23 | 23 | 100.0% |
| MET201 · June 2026 (Supplementary) | 19 | 17 | 111.8% |
| MET201 · May 2025 (Regular) | 14 | 13 | 107.7% |
| MET201 · November 2024 (Regular) | 17 | 16 | 106.2% |
| MET202 · April 2025 (Regular) | 29 | 29 | 100.0% |
| MET202 · January 2024 (Supplementary) | 23 | 20 | 115.0% |
| MET202 · January 2026 (Supplementary) | 20 | 20 | 100.0% |
| MET202 · July 2021 (Regular) | 26 | 28 | 92.9% |
| MET202 · June 2022 (Regular) | 16 | 16 | 100.0% |
| MET202 · June 2023 (Regular) | 22 | 21 | 104.8% |
| MET202 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| MET202 · May 2024 (Regular) | 16 | 16 | 100.0% |
| MET202 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| MET203 · December 2020 (Regular) | 5 | 5 | 100.0% |
| MET203 · December 2021 (Regular) | 19 | 18 | 105.6% |
| MET203 · December 2022 (Regular) | 10 | 10 | 100.0% |
| MET203 · December 2023 (Regular) | 17 | 17 | 100.0% |
| MET203 · December 2025 (Supplementary) | 17 | 17 | 100.0% |
| MET203 · June 2026 (Supplementary) | 15 | 15 | 100.0% |
| MET203 · May 2025 (Regular) | 19 | 20 | 95.0% |
| MET203 · November 2024 (Regular) | 19 | 19 | 100.0% |
| MET204 · April 2025 (Regular) | 29 | 29 | 100.0% |
| MET204 · December 2025 (Supplementary) | 22 | 22 | 100.0% |
| MET204 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| MET204 · July 2021 (Regular) | 20 | 20 | 100.0% |
| MET204 · June 2022 (Regular) | 15 | 14 | 107.1% |
| MET204 · June 2023 (Regular) | 11 | 30 | 36.7% |
| MET204 · June 2023 (Supplementary) | 30 | 30 | 100.0% |
| MET204 · May 2024 (Regular) | 10 | 10 | 100.0% |
| MET204 · May 2026 (Supplementary) | 29 | 28 | 103.6% |
| MET205 · December 2020 (Regular) | 14 | 14 | 100.0% |
| MET205 · December 2021 (Regular) | 19 | 18 | 105.6% |
| MET205 · December 2022 (Regular) | 22 | 20 | 110.0% |
| MET205 · December 2023 (Regular) | 25 | 25 | 100.0% |
| MET205 · December 2023 (Supplementary) | 31 | 29 | 106.9% |
| MET205 · December 2025 (Supplementary) | 27 | 27 | 100.0% |
| MET205 · June 2026 (Supplementary) | 18 | 17 | 105.9% |
| MET205 · May 2025 (Regular) | 14 | 12 | 116.7% |
| MET205 · November 2024 (Regular) | 14 | 14 | 100.0% |
| MET206 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MET206 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| MET206 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| MET206 · July 2021 (Regular) | 21 | 21 | 100.0% |
| MET206 · June 2022 (Regular) | 21 | 21 | 100.0% |
| MET206 · June 2023 (Regular) | 14 | 30 | 46.7% |
| MET206 · June 2023 (Supplementary) | 26 | 26 | 100.0% |
| MET206 · May 2024 (Regular) | 11 | 11 | 100.0% |
| MET206 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| MET285 · December 2020 (Regular) | 7 | 7 | 100.0% |
| MET296 · July 2021 (Regular) | 7 | 8 | 87.5% |
| MET296 · June 2022 (Regular) | 7 | 7 | 100.0% |
| MET296 · June 2023 (Regular) | 10 | 8 | 125.0% |
| MET296 · May 2025 (Regular) | 25 | 24 | 104.2% |
| MET301 · December 2021 (Regular) | 18 | 15 | 120.0% |
| MET301 · December 2022 (Regular) | 11 | 10 | 110.0% |
| MET301 · December 2023 (Regular) | 14 | 14 | 100.0% |
| MET301 · June 2024 (Supplementary) | 30 | 29 | 103.4% |
| MET301 · June 2026 (Supplementary) | 25 | 24 | 104.2% |
| MET301 · May 2025 (Supplementary) | 21 | 22 | 95.5% |
| MET301 · November 2024 (Regular) | 12 | 11 | 109.1% |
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
| MET303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| MET303 · November 2024 (Regular) | 23 | 23 | 100.0% |
| MET303 · November 2025 (Regular) | 21 | 21 | 100.0% |
| MET304 · December 2025 (Supplementary) | 26 | 26 | 100.0% |
| MET304 · January 2024 (Supplementary) | 22 | 28 | 78.6% |
| MET304 · June 2022 (Regular) | 30 | 30 | 100.0% |
| MET304 · June 2023 (Regular) | 18 | 25 | 72.0% |
| MET304 · May 2023 (Supplementary) | 19 | 28 | 67.9% |
| MET304 · May 2024 (Regular) | 13 | 13 | 100.0% |
| MET305 · December 2021 (Regular) | 16 | 16 | 100.0% |
| MET305 · December 2022 (Regular) | 24 | 24 | 100.0% |
| MET305 · December 2023 (Regular) | 25 | 24 | 104.2% |
| MET305 · June 2026 (Supplementary) | 24 | 22 | 109.1% |
| MET305 · May 2025 (Regular) | 26 | 26 | 100.0% |
| MET305 · November 2024 (Regular) | 10 | 10 | 100.0% |
| MET305 · November 2025 (Regular) | 28 | 28 | 100.0% |
| MET306 · April 2025 (Regular) | 27 | 27 | 100.0% |
| MET306 · December 2025 (Supplementary) | 20 | 19 | 105.3% |
| MET306 · January 2024 (Supplementary) | 27 | 27 | 100.0% |
| MET306 · June 2022 (Regular) | 8 | 28 | 28.6% |
| MET306 · June 2023 (Regular) | 28 | 30 | 93.3% |
| MET306 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| MET306 · May 2024 (Regular) | 24 | 24 | 100.0% |
| MET307 · December 2021 (Regular) | 23 | 23 | 100.0% |
| MET307 · December 2022 (Regular) | 18 | 18 | 100.0% |
| MET307 · December 2023 (Regular) | 23 | 29 | 79.3% |
| MET307 · June 2026 (Supplementary) | 21 | 17 | 123.5% |
| MET307 · May 2025 (Supplementary) | 24 | 30 | 80.0% |
| MET307 · November 2024 (Regular) | 9 | 27 | 33.3% |
| MET307 · November 2025 (Regular) | 29 | 30 | 96.7% |
| MET312 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MET312 · December 2025 (Supplementary) | 22 | 21 | 104.8% |
| MET312 · January 2024 (Supplementary) | 12 | 10 | 120.0% |
| MET312 · June 2022 (Regular) | 23 | 23 | 100.0% |
| MET312 · June 2023 (Regular) | 22 | 21 | 104.8% |
| MET312 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| MET352 · January 2024 (Supplementary) | 28 | 28 | 100.0% |
| MET352 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET352 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET372 · April 2025 (Regular) | 28 | 27 | 103.7% |
| MET372 · December 2025 (Supplementary) | 24 | 22 | 109.1% |
| MET372 · January 2024 (Supplementary) | 20 | 20 | 100.0% |
| MET372 · June 2022 (Regular) | 24 | 24 | 100.0% |
| MET372 · June 2023 (Regular) | 23 | 23 | 100.0% |
| MET372 · May 2023 (Supplementary) | 28 | 28 | 100.0% |
| MET372 · May 2024 (Supplementary) | 20 | 19 | 105.3% |
| MET397 · December 2021 (Regular) | 9 | 9 | 100.0% |
| MET397 · December 2023 (Regular) | 16 | 21 | 76.2% |
| MET397 · December 2024 (Regular) | 8 | 8 | 100.0% |
| MET398 · June 2022 (Regular) | 20 | 20 | 100.0% |
| MET401 · April 2025 (Supplementary) | 10 | 11 | 90.9% |
| MET401 · December 2022 (Regular) | 12 | 12 | 100.0% |
| MET401 · December 2023 (Regular) | 13 | 13 | 100.0% |
| MET401 · May 2023 (Supplementary) | 21 | 21 | 100.0% |
| MET401 · May 2024 (Supplementary) | 15 | 15 | 100.0% |
| MET401 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| MET401 · November 2024 (Regular) | 10 | 21 | 47.6% |
| MET402 · August 2024 (Supplementary) | 13 | 12 | 108.3% |
| MET402 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MET402 · May 2024 (Regular) | 13 | 13 | 100.0% |
| MET402 · October 2023 (Supplementary) | 28 | 28 | 100.0% |
| MET402 · September 2025 (Supplementary) | 30 | 28 | 107.1% |
| MET402 · September 2026 (Supplementary) | 21 | 21 | 100.0% |
| MET413 · December 2022 (Regular) | 23 | 23 | 100.0% |
| MET413 · December 2023 (Regular) | 24 | 30 | 80.0% |
| MET413 · May 2023 (Supplementary) | 30 | 28 | 107.1% |
| MET413 · May 2024 (Supplementary) | 25 | 25 | 100.0% |
| MET413 · May 2026 (Supplementary) | 24 | 23 | 104.3% |
| MET413 · November 2024 (Regular) | 21 | 30 | 70.0% |
| MET414 · August 2024 (Supplementary) | 21 | 27 | 77.8% |
| MET414 · Jwte 2023 (Regular) | 23 | 26 | 88.5% |
| MET414 · May 2024 (Regular) | 24 | 25 | 96.0% |
| MET414 · September 2026 (Supplementary) | 19 | 19 | 100.0% |
| MET416 · June 2023 (Regular) | 2 | 2 | 100.0% |
| MET416 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET416 · September 2026 (Supplementary) | 19 | 19 | 100.0% |
| MET445 · April 2025 (Supplementary) | 25 | 24 | 104.2% |
| MET445 · December 2022 (Regular) | 27 | 27 | 100.0% |
| MET445 · May 2023 (Supplementary) | 30 | 30 | 100.0% |
| MET445 · May 2024 (Supplementary) | 30 | 28 | 107.1% |
| MET445 · May 2026 (Supplementary) | 23 | 23 | 100.0% |
| MET445 · November 2024 (Regular) | 27 | 27 | 100.0% |
| MET458 · June 2023 (Regular) | 25 | 30 | 83.3% |
| MET458 · May 2024 (Regular) | 24 | 28 | 85.7% |
| MET463 · April 2025 (Supplementary) | 23 | 19 | 121.1% |
| MET463 · December 2022 (Regular) | 15 | 15 | 100.0% |
| MET463 · December 2023 (Regular) | 12 | 12 | 100.0% |
| MET463 · May 2023 (Supplementary) | 20 | 26 | 76.9% |
| MET463 · May 2024 (Supplementary) | 15 | 13 | 115.4% |
| MET463 · May 2026 (Supplementary) | 27 | 26 | 103.8% |
| MET463 · November 2024 (Regular) | 24 | 23 | 104.3% |
| MET463 · November 2025 (Regular) | 23 | 23 | 100.0% |
| MET464 · June 2023 (Regular) | 9 | 18 | 50.0% |
| MET464 · May 2024 (Regular) | 20 | 24 | 83.3% |
| MET464 · September 2026 (Supplementary) | 22 | 22 | 100.0% |
| MET466 · June 2023 (Regular) | 18 | 18 | 100.0% |
| MET466 · May 2024 (Regular) | 30 | 30 | 100.0% |
| MET466 · October 2023 (Supplementary) | 22 | 21 | 104.8% |
| MET468 · August 2024 (Supplementary) | 6 | 5 | 120.0% |
| MET468 · May 2024 (Regular) | 21 | 21 | 100.0% |
| MET468 · September 2026 (Supplementary) | 21 | 20 | 105.0% |
| MET478 · June 2023 (Regular) | 24 | 23 | 104.3% |
| MET478 · October 2023 (Supplementary) | 22 | 22 | 100.0% |
| MP469 · January 2024 (Supplementary) | 42 | 42 | 100.0% |
| MP469 · June 2022 (Regular) | 108 | 102 | 105.9% |
| MP469 · June 2023 (Supplementary) | 78 | 78 | 100.0% |
| MP469 · May 2019 (Regular) | 54 | 54 | 100.0% |
| MP469 · May 2024 (Supplementary) | 54 | 54 | 100.0% |
| MP469 · October 2019 (Supplementary) | 18 | 18 | 100.0% |
| MP469 · October 2022 (Supplementary) | 12 | 12 | 100.0% |
| MP469 · September 2020 (Supplementary) | 24 | 24 | 100.0% |
| MR201 · December 2018 (Regular) | 8 | 7 | 114.3% |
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
| MR205 · December 2018 (Regular) | 8 | 18 | 44.4% |
| MR205 · December 2019 (Regular) | 18 | 15 | 120.0% |
| MR205 · December 2020 (Supplementary) | 12 | 11 | 109.1% |
| MR205 · December 2022 (Supplementary) | 14 | 13 | 107.7% |
| MR205 · December 2023 (Supplementary) | 12 | 11 | 109.1% |
| MR205 · January 2022 (Supplementary) | 14 | 17 | 82.4% |
| MR205 · June 2024 (Supplementary) | 26 | 25 | 104.0% |
| MR205 · May 2019 (Supplementary) | 8 | 7 | 114.3% |
| MR205 · September 2020 (Supplementary) | 8 | 8 | 100.0% |
| MR301 · December 2020 (Regular) | 10 | 10 | 100.0% |
| MR301 · December 2023 (Supplementary) | 9 | 9 | 100.0% |
| MR301 · January 2022 (Supplementary) | 15 | 13 | 115.4% |
| MR301 · January 2023 (Supplementary) | 12 | 12 | 100.0% |
| MR301 · June 2024 (Supplementary) | 5 | 3 | 166.7% |
| MR301 · September 2020 (Supplementary) | 13 | 20 | 65.0% |
| MR302 · July 2021 (Regular) | 18 | 17 | 105.9% |
| MR303 · December 2019 (Regular) | 8 | 8 | 100.0% |
| MR303 · December 2020 (Regular) | 12 | 12 | 100.0% |
| MR303 · December 2023 (Supplementary) | 8 | 8 | 100.0% |
| MR303 · January 2023 (Supplementary) | 14 | 13 | 107.7% |
| MR303 · June 2024 (Supplementary) | 16 | 14 | 114.3% |
| MR303 · September 2020 (Supplementary) | 19 | 24 | 79.2% |
| MR304 · January 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR304 · July 2021 (Regular) | 13 | 13 | 100.0% |
| MR304 · May 2022 (Supplementary) | 10 | 10 | 100.0% |
| MR304 · May 2023 (Supplementary) | 9 | 5 | 180.0% |
| MR304 · May 2024 (Supplementary) | 10 | 8 | 125.0% |
| MR305 · December 2019 (Regular) | 23 | 19 | 121.1% |
| MR305 · December 2020 (Regular) | 7 | 7 | 100.0% |
| MR305 · January 2022 (Supplementary) | 20 | 19 | 105.3% |
| MR305 · January 2023 (Supplementary) | 15 | 11 | 136.4% |
| MR305 · June 2024 (Supplementary) | 8 | 1 | 800.0% |
| MR305 · September 2020 (Supplementary) | 11 | 11 | 100.0% |
| MR306 · July 2021 (Regular) | 7 | 6 | 116.7% |
| MR306 · May 2022 (Supplementary) | 18 | 18 | 100.0% |
| MR306 · May 2023 (Supplementary) | 17 | 17 | 100.0% |
| MR307 · December 2019 (Regular) | 6 | 6 | 100.0% |
| MR307 · December 2020 (Regular) | 11 | 9 | 122.2% |
| MR307 · December 2023 (Supplementary) | 7 | 7 | 100.0% |
| MR307 · January 2022 (Supplementary) | 22 | 23 | 95.7% |
| MR307 · January 2023 (Supplementary) | 18 | 17 | 105.9% |
| MR307 · September 2020 (Supplementary) | 19 | 12 | 158.3% |
| MR308 · July 2021 (Regular) | 11 | 11 | 100.0% |
| MR308 · May 2022 (Supplementary) | 7 | 5 | 140.0% |
| MR352 · July 2021 (Regular) | 14 | 14 | 100.0% |
| MR362 · July 2021 (Regular) | 8 | 8 | 100.0% |
| MR363 · December 2019 (Regular) | 22 | 23 | 95.7% |
| MR363 · December 2020 (Regular) | 12 | 11 | 109.1% |
| MR363 · December 2023 (Supplementary) | 14 | 14 | 100.0% |
| MR363 · January 2022 (Supplementary) | 15 | 13 | 115.4% |
| MR363 · January 2023 (Supplementary) | 11 | 9 | 122.2% |
| MR363 · June 2024 (Supplementary) | 19 | 17 | 111.8% |
| MR363 · September 2020 (Supplementary) | 16 | 15 | 106.7% |
| MR364 · July 2021 (Regular) | 8 | 8 | 100.0% |
| MR364 · June 2020 (Regular) | 12 | 12 | 100.0% |
| MR401 · December 2020 (Regular) | 9 | 9 | 100.0% |
| MR401 · December 2021 (Regular) | 14 | 21 | 66.7% |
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
| MR407 · December 2021 (Regular) | 7 | 6 | 116.7% |
| MR407 · January 2023 (Supplementary) | 9 | 8 | 112.5% |
| MR407 · May 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR409 · December 2020 (Regular) | 14 | 13 | 107.7% |
| MR409 · December 2021 (Regular) | 13 | 11 | 118.2% |
| MR409 · June 2022 (Supplementary) | 8 | 7 | 114.3% |
| MR409 · May 2024 (Supplementary) | 13 | 8 | 162.5% |
| MR463 · December 2021 (Regular) | 10 | 10 | 100.0% |
| MR465 · August 2021 (Supplementary) | 8 | 7 | 114.3% |
| MR465 · December 2021 (Regular) | 12 | 12 | 100.0% |
| MR465 · December 2023 (Supplementary) | 8 | 8 | 100.0% |
| MR465 · January 2023 (Supplementary) | 9 | 9 | 100.0% |
| MR465 · June 2022 (Supplementary) | 15 | 14 | 107.1% |
| MR465 · May 2024 (Supplementary) | 8 | 17 | 47.1% |
| MR468 · August 2021 (Supplementary) | 9 | 8 | 112.5% |
| MR468 · June 2022 (Regular) | 11 | 11 | 100.0% |
| MR468 · June 2023 (Supplementary) | 8 | 7 | 114.3% |
| MR468 · May 2024 (Supplementary) | 8 | 8 | 100.0% |
| MR469 · January 2023 (Supplementary) | 20 | 23 | 87.0% |
| MRT201 · December 2020 (Regular) | 21 | 21 | 100.0% |
| MRT201 · December 2021 (Regular) | 15 | 15 | 100.0% |
| MRT201 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MRT201 · December 2023 (Regular) | 10 | 20 | 50.0% |
| MRT201 · December 2025 (Supplementary) | 18 | 18 | 100.0% |
| MRT201 · June 2024 (Supplementary) | 20 | 20 | 100.0% |
| MRT201 · June 2026 (Supplementary) | 22 | 21 | 104.8% |
| MRT201 · May 2025 (Regular) | 20 | 20 | 100.0% |
| MRT201 · November 2024 (Regular) | 19 | 20 | 95.0% |
| MRT202 · April 2025 (Regular) | 20 | 20 | 100.0% |
| MRT202 · January 2024 (Supplementary) | 16 | 11 | 145.5% |
| MRT202 · January 2026 (Supplementary) | 21 | 21 | 100.0% |
| MRT202 · July 2021 (Regular) | 22 | 21 | 104.8% |
| MRT202 · June 2022 (Regular) | 17 | 16 | 106.2% |
| MRT202 · June 2023 (Regular) | 23 | 23 | 100.0% |
| MRT202 · June 2023 (Supplementary) | 18 | 30 | 60.0% |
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
| MRT204 · January 2026 (Supplementary) | 28 | 27 | 103.7% |
| MRT204 · July 2021 (Regular) | 12 | 12 | 100.0% |
| MRT204 · June 2022 (Regular) | 20 | 18 | 111.1% |
| MRT204 · June 2023 (Regular) | 17 | 20 | 85.0% |
| MRT204 · June 2023 (Supplementary) | 25 | 20 | 125.0% |
| MRT204 · May 2024 (Regular) | 14 | 13 | 107.7% |
| MRT204 · May 2026 (Supplementary) | 26 | 26 | 100.0% |
| MRT205 · December 2020 (Regular) | 27 | 27 | 100.0% |
| MRT205 · December 2021 (Regular) | 21 | 21 | 100.0% |
| MRT205 · December 2022 (Regular) | 15 | 15 | 100.0% |
| MRT205 · December 2023 (Regular) | 19 | 19 | 100.0% |
| MRT205 · December 2025 (Supplementary) | 20 | 18 | 111.1% |
| MRT205 · June 2024 (Supplementary) | 26 | 26 | 100.0% |
| MRT205 · June 2026 (Supplementary) | 21 | 21 | 100.0% |
| MRT205 · May 2025 (Regular) | 22 | 22 | 100.0% |
| MRT205 · November 2024 (Regular) | 17 | 20 | 85.0% |
| MRT206 · April 2025 (Regular) | 25 | 25 | 100.0% |
| MRT206 · January 2024 (Supplementary) | 19 | 16 | 118.8% |
| MRT206 · January 2026 (Supplementary) | 30 | 30 | 100.0% |
| MRT206 · July 2021 (Regular) | 19 | 19 | 100.0% |
| MRT206 · June 2022 (Regular) | 24 | 25 | 96.0% |
| MRT206 · June 2023 (Regular) | 16 | 16 | 100.0% |
| MRT206 · June 2023 (Supplementary) | 26 | 25 | 104.0% |
| MRT206 · May 2024 (Regular) | 10 | 29 | 34.5% |
| MRT206 · May 2026 (Supplementary) | 25 | 25 | 100.0% |
| MRT281 · December 2020 (Regular) | 12 | 12 | 100.0% |
| MRT281 · December 2022 (Regular) | 14 | 15 | 93.3% |
| MRT281 · December 2023 (Regular) | 0 | 14 | 0.0% |
| MRT281 · December 2024 (Regular) | 14 | 14 | 100.0% |
| MRT282 · July 2021 (Regular) | 17 | 20 | 85.0% |
| MRT282 · May 2025 (Regular) | 24 | 26 | 92.3% |
| MRT292 · May 2025 (Regular) | 20 | 21 | 95.2% |
| MRT294 · July 2021 (Regular) | 10 | 10 | 100.0% |
| MRT294 · June 2023 (Regular) | 18 | 18 | 100.0% |
| MRT301 · June 2026 (Supplementary) | 26 | 25 | 104.0% |
| MRT302 · January 2024 (Supplementary) | 27 | 24 | 112.5% |
| MRT302 · June 2022 (Regular) | 9 | 7 | 128.6% |
| MRT302 · June 2023 (Regular) | 21 | 21 | 100.0% |
| MRT302 · May 2023 (Supplementary) | 26 | 24 | 108.3% |
| MRT302 · May 2024 (Regular) | 23 | 22 | 104.5% |
| MRT303 · December 2021 (Regular) | 20 | 20 | 100.0% |
| MRT303 · December 2022 (Regular) | 16 | 15 | 106.7% |
| MRT303 · December 2023 (Regular) | 19 | 24 | 79.2% |
| MRT303 · June 2024 (Supplementary) | 30 | 27 | 111.1% |
| MRT303 · June 2026 (Supplementary) | 27 | 24 | 112.5% |
| MRT303 · May 2025 (Supplementary) | 22 | 22 | 100.0% |
| MRT303 · November 2024 (Regular) | 23 | 29 | 79.3% |
| MRT303 · November 2025 (Regular) | 26 | 26 | 100.0% |
| MRT304 · December 2025 (Supplementary) | 20 | 18 | 111.1% |
| MRT304 · January 2024 (Supplementary) | 24 | 23 | 104.3% |
| MRT304 · June 2022 (Regular) | 26 | 25 | 104.0% |
| MRT304 · June 2023 (Regular) | 12 | 23 | 52.2% |
| MRT304 · May 2023 (Supplementary) | 27 | 25 | 108.0% |
| MRT304 · May 2024 (Regular) | 9 | 9 | 100.0% |
| MRT305 · December 2021 (Regular) | 11 | 11 | 100.0% |
| MRT305 · December 2022 (Regular) | 24 | 24 | 100.0% |
| MRT305 · December 2023 (Regular) | 19 | 17 | 111.8% |
| MRT305 · June 2026 (Supplementary) | 24 | 21 | 114.3% |
| MRT305 · May 2025 (Regular) | 24 | 23 | 104.3% |
| MRT305 · November 2024 (Regular) | 29 | 27 | 107.4% |
| MRT305 · November 2025 (Regular) | 26 | 24 | 108.3% |
| MRT306 · April 2025 (Regular) | 28 | 28 | 100.0% |
| MRT306 · December 2025 (Supplementary) | 19 | 19 | 100.0% |
| MRT306 · January 2024 (Supplementary) | 23 | 20 | 115.0% |
| MRT306 · June 2022 (Regular) | 24 | 24 | 100.0% |
| MRT306 · June 2023 (Regular) | 18 | 31 | 58.1% |
| MRT306 · May 2023 (Supplementary) | 23 | 23 | 100.0% |
| MRT306 · May 2024 (Regular) | 20 | 20 | 100.0% |
| MRT307 · December 2021 (Regular) | 12 | 12 | 100.0% |
| MRT307 · December 2022 (Regular) | 17 | 17 | 100.0% |
| MRT307 · December 2023 (Regular) | 16 | 16 | 100.0% |
| MRT307 · June 2026 (Supplementary) | 6 | 5 | 120.0% |
| MRT307 · May 2025 (Supplementary) | 23 | 24 | 95.8% |
| MRT307 · November 2024 (Regular) | 15 | 15 | 100.0% |
| MRT307 · November 2025 (Regular) | 27 | 27 | 100.0% |
| MRT312 · June 2022 (Regular) | 1 | 20 | 5.0% |
| MRT322 · April 2025 (Regular) | 22 | 22 | 100.0% |
| MRT322 · December 2025 (Supplementary) | 29 | 29 | 100.0% |
| MRT322 · January 2024 (Supplementary) | 2 | 2 | 100.0% |
| MRT322 · June 2022 (Regular) | 14 | 14 | 100.0% |
| MRT322 · June 2023 (Regular) | 17 | 17 | 100.0% |
| MRT322 · May 2024 (Regular) | 11 | 11 | 100.0% |
| MRT342 · April 2025 (Regular) | 30 | 30 | 100.0% |
| MRT342 · May 2024 (Supplementary) | 25 | 24 | 104.2% |
| MRT393 · December 2024 (Regular) | 26 | 28 | 92.9% |
| MRT395 · December 2021 (Regular) | 14 | 21 | 66.7% |
| MRT395 · December 2023 (Regular) | 10 | 14 | 71.4% |
| MRT396 · June 2024 (Regular) | 1 | 10 | 10.0% |
| MRT401 · April 2025 (Supplementary) | 20 | 20 | 100.0% |
| MRT401 · December 2022 (Regular) | 20 | 26 | 76.9% |
| MRT401 · December 2023 (Regular) | 26 | 24 | 108.3% |
| MRT401 · May 2024 (Supplementary) | 29 | 28 | 103.6% |
| MRT401 · November 2024 (Regular) | 15 | 15 | 100.0% |
| MRT401 · November 2025 (Regular) | 2 | 2 | 100.0% |
| MRT402 · June 2023 (Regular) | 14 | 14 | 100.0% |
| MRT402 · May 2024 (Regular) | 27 | 30 | 90.0% |
| MRT402 · September 2025 (Supplementary) | 29 | 27 | 107.4% |
| MRT414 · May 2024 (Regular) | 7 | 20 | 35.0% |
| MRT428 · June 2023 (Regular) | 23 | 24 | 95.8% |
| MRT428 · May 2024 (Regular) | 14 | 14 | 100.0% |
| MRT433 · April 2025 (Supplementary) | 11 | 19 | 57.9% |
| MRT433 · December 2022 (Regular) | 10 | 10 | 100.0% |
| MRT433 · December 2023 (Regular) | 14 | 20 | 70.0% |
| MRT433 · May 2023 (Supplementary) | 22 | 22 | 100.0% |
| MRT433 · May 2026 (Supplementary) | 24 | 25 | 96.0% |
| MRT433 · November 2024 (Regular) | 22 | 24 | 91.7% |
| MRT433 · November 2025 (Regular) | 7 | 7 | 100.0% |
| MRT434 · June 2023 (Regular) | 25 | 25 | 100.0% |
| MRT434 · May 2024 (Regular) | 18 | 18 | 100.0% |
| MRT453 · December 2023 (Regular) | 16 | 16 | 100.0% |
| MRT453 · May 2024 (Supplementary) | 10 | 7 | 142.9% |
| MRT456 · June 2023 (Regular) | 17 | 21 | 81.0% |
| MRT456 · May 2024 (Regular) | 18 | 19 | 94.7% |
| PBADT304 · May 2026 (Supplementary) | 9 | 9 | 100.0% |
| PBCCT304 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PBCCT304 · November 2025 (Regular) | 2 | 2 | 100.0% |
| PBCET304 · May 2026 (Supplementary) | 17 | 15 | 113.3% |
| PBCET304 · November 2025 (Regular) | 19 | 19 | 100.0% |
| PBCST304 · May 2026 (Supplementary) | 7 | 21 | 33.3% |
| PBCST304 · November 2025 (Regular) | 6 | 6 | 100.0% |
| PBECT304 · May 2026 (Supplementary) | 7 | 7 | 100.0% |
| PBECT304 · November 2025 (Regular) | 10 | 10 | 100.0% |
| PBEET304 · May 2026 (Supplementary) | 16 | 15 | 106.7% |
| PBEET304 · November 2025 (Regular) | 8 | 16 | 50.0% |
| PBMET304 · November 2025 (Regular) | 23 | 23 | 100.0% |
| PCAIT302 · May 2026 (Supplementary) | 26 | 26 | 100.0% |
| PCAIT302 · November 2025 (Regular) | 9 | 9 | 100.0% |
| PCCET205 · May 2025 (Regular) | 20 | 20 | 100.0% |
| PCCET302 · May 2026 (Supplementary) | 10 | 10 | 100.0% |
| PCCET302 · November 2025 (Regular) | 22 | 23 | 95.7% |
| PCCET303 · May 2026 (Supplementary) | 9 | 8 | 112.5% |
| PCCET303 · November 2025 (Regular) | 16 | 16 | 100.0% |
| PCCST205 · May 2025 (Regular) | 23 | 24 | 95.8% |
| PCCST302 · May 2026 (Supplementary) | 9 | 8 | 112.5% |
| PCCST302 · November 2025 (Regular) | 2 | 2 | 100.0% |
| PCCST303 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PCCST303 · November 2025 (Regular) | 7 | 7 | 100.0% |
| PCECT205 · May 2025 (Regular) | 22 | 22 | 100.0% |
| PCECT302 · May 2026 (Supplementary) | 8 | 7 | 114.3% |
| PCECT302 · November 2025 (Regular) | 22 | 21 | 104.8% |
| PCECT303 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| PCECT303 · November 2025 (Regular) | 24 | 24 | 100.0% |
| PCEET205 · May 2025 (Regular) | 21 | 21 | 100.0% |
| PCEET302 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| PCEET302 · November 2025 (Regular) | 24 | 24 | 100.0% |
| PCEET303 · May 2026 (Supplementary) | 10 | 10 | 100.0% |
| PCEET303 · November 2025 (Regular) | 27 | 27 | 100.0% |
| PCMET205 · May 2025 (Regular) | 21 | 22 | 95.5% |
| PCMRT205 · May 2025 (Regular) | 8 | 8 | 100.0% |
| PCMRT302 · November 2025 (Regular) | 8 | 8 | 100.0% |
| PCMRT303 · November 2025 (Regular) | 10 | 10 | 100.0% |
| PH100 · April 2018 (Regular) | 12 | 48 | 25.0% |
| PH100 · December 2017 (Regular) | 12 | 48 | 25.0% |
| PH100 · December 2018 (Regular) | 0 | 60 | 0.0% |
| PH100 · May 2019 (Regular) | 6 | 54 | 11.1% |
| PHT100 · December 2019 (Regular) | 168 | 180 | 93.3% |
| PHT100 · December 2020 (Regular) | 144 | 144 | 100.0% |
| PHT100 · December 2021 (Regular) | 138 | 132 | 104.5% |
| PHT100 · December 2022 (Regular) | 108 | 108 | 100.0% |
| PHT100 · December 2023 (Regular) | 90 | 90 | 100.0% |
| PHT100 · July 2021 (Regular) | 156 | 150 | 104.0% |
| PHT100 · June 2023 (Regular) | 138 | 132 | 104.5% |
| PHT100 · May 2024 (Regular) | 162 | 162 | 100.0% |
| PHT110 · December 2023 (Regular) | 30 | 30 | 100.0% |
| PHT110 · July 2021 (Regular) | 66 | 75 | 88.0% |
| PHT110 · June 2022 (Regular) | 45 | 45 | 100.0% |
| PHT110 · June 2023 (Regular) | 27 | 66 | 40.9% |
| PHT110 · May 2024 (Regular) | 69 | 69 | 100.0% |
| RAT201 · December 2021 (Regular) | 10 | 9 | 111.1% |
| RAT201 · December 2022 (Regular) | 28 | 27 | 103.7% |
| RAT201 · December 2023 (Regular) | 7 | 7 | 100.0% |
| RAT201 · December 2025 (Supplementary) | 29 | 24 | 120.8% |
| RAT201 · June 2024 (Supplementary) | 23 | 21 | 109.5% |
| RAT201 · June 2026 (Supplementary) | 29 | 27 | 107.4% |
| RAT201 · May 2025 (Regular) | 9 | 8 | 112.5% |
| RAT201 · November 2024 (Regular) | 10 | 10 | 100.0% |
| RAT202 · April 2025 (Regular) | 12 | 12 | 100.0% |
| RAT202 · January 2024 (Supplementary) | 10 | 10 | 100.0% |
| RAT202 · January 2026 (Supplementary) | 20 | 19 | 105.3% |
| RAT202 · June 2022 (Regular) | 10 | 10 | 100.0% |
| RAT202 · June 2023 (Regular) | 10 | 10 | 100.0% |
| RAT202 · June 2023 (Supplementary) | 14 | 14 | 100.0% |
| RAT202 · May 2024 (Regular) | 9 | 9 | 100.0% |
| RAT202 · May 2026 (Supplementary) | 21 | 20 | 105.0% |
| RAT203 · December 2021 (Regular) | 13 | 12 | 108.3% |
| RAT203 · December 2022 (Regular) | 12 | 12 | 100.0% |
| RAT203 · December 2023 (Regular) | 13 | 13 | 100.0% |
| RAT203 · December 2025 (Supplementary) | 27 | 27 | 100.0% |
| RAT203 · June 2026 (Supplementary) | 19 | 18 | 105.6% |
| RAT203 · May 2025 (Regular) | 18 | 18 | 100.0% |
| RAT203 · November 2024 (Regular) | 11 | 11 | 100.0% |
| RAT204 · January 2024 (Supplementary) | 30 | 30 | 100.0% |
| RAT204 · June 2022 (Regular) | 24 | 22 | 109.1% |
| RAT204 · June 2023 (Regular) | 23 | 22 | 104.5% |
| RAT204 · May 2024 (Regular) | 10 | 30 | 33.3% |
| RAT205 · December 2021 (Regular) | 18 | 18 | 100.0% |
| RAT205 · December 2022 (Regular) | 14 | 14 | 100.0% |
| RAT205 · December 2023 (Regular) | 13 | 13 | 100.0% |
| RAT205 · December 2025 (Supplementary) | 21 | 20 | 105.0% |
| RAT205 · June 2024 (Supplementary) | 17 | 16 | 106.2% |
| RAT205 · June 2026 (Supplementary) | 24 | 23 | 104.3% |
| RAT205 · May 2025 (Regular) | 24 | 24 | 100.0% |
| RAT205 · November 2024 (Regular) | 14 | 13 | 107.7% |
| RAT206 · April 2025 (Regular) | 24 | 21 | 114.3% |
| RAT206 · January 2024 (Supplementary) | 18 | 21 | 85.7% |
| RAT206 · January 2026 (Supplementary) | 24 | 22 | 109.1% |
| RAT206 · June 2022 (Regular) | 17 | 21 | 81.0% |
| RAT206 · June 2023 (Regular) | 13 | 13 | 100.0% |
| RAT206 · June 2023 (Supplementary) | 31 | 28 | 110.7% |
| RAT206 · May 2024 (Regular) | 20 | 19 | 105.3% |
| RAT206 · May 2026 (Supplementary) | 30 | 28 | 107.1% |
| RAT281 · December 2021 (Regular) | 22 | 22 | 100.0% |
| RAT281 · December 2023 (Regular) | 22 | 27 | 81.5% |
| RAT281 · December 2024 (Regular) | 26 | 28 | 92.9% |
| RAT281 · Decembet 2022 (Regular) | 23 | 23 | 100.0% |
| RAT282 · June 2022 (Regular) | 17 | 18 | 94.4% |
| RAT282 · June 2023 (Regular) | 22 | 22 | 100.0% |
| RAT282 · May 2025 (Regular) | 1 | 13 | 7.7% |
| RAT292 · June 2023 (Regular) | 18 | 16 | 112.5% |
| RAT301 · December 2022 (Regular) | 22 | 22 | 100.0% |
| RAT301 · December 2023 (Regular) | 27 | 26 | 103.8% |
| RAT301 · May 2025 (Supplementary) | 28 | 28 | 100.0% |
| RAT301 · November 2024 (Regular) | 29 | 29 | 100.0% |
| RAT301 · November 2025 (Regular) | 30 | 30 | 100.0% |
| RAT302 · December 2025 (Supplementary) | 24 | 24 | 100.0% |
| RAT302 · January 2024 (Supplementary) | 17 | 17 | 100.0% |
| RAT302 · June 2023 (Regular) | 21 | 21 | 100.0% |
| RAT302 · May 2024 (Regular) | 20 | 20 | 100.0% |
| RAT303 · December 2022 (Regular) | 16 | 16 | 100.0% |
| RAT303 · December 2023 (Regular) | 10 | 10 | 100.0% |
| RAT303 · June 2024 (Supplementary) | 27 | 28 | 96.4% |
| RAT303 · June 2026 (Supplementary) | 23 | 23 | 100.0% |
| RAT303 · May 2025 (Supplementary) | 27 | 27 | 100.0% |
| RAT303 · November 2024 (Regular) | 15 | 15 | 100.0% |
| RAT303 · November 2025 (Regular) | 28 | 28 | 100.0% |
| RAT304 · December 2025 (Supplementary) | 18 | 18 | 100.0% |
| RAT304 · January 2024 (Supplementary) | 25 | 24 | 104.2% |
| RAT304 · June 2023 (Regular) | 21 | 20 | 105.0% |
| RAT304 · May 2024 (Regular) | 10 | 10 | 100.0% |
| RAT305 · December 2022 (Regular) | 26 | 30 | 86.7% |
| RAT305 · December 2023 (Regular) | 30 | 30 | 100.0% |
| RAT305 · June 2026 (Supplementary) | 26 | 25 | 104.0% |
| RAT305 · November 2024 (Regular) | 15 | 15 | 100.0% |
| RAT306 · April 2025 (Regular) | 27 | 28 | 96.4% |
| RAT306 · December 2025 (Supplementary) | 28 | 28 | 100.0% |
| RAT306 · January 2024 (Supplementary) | 18 | 16 | 112.5% |
| RAT306 · June 2023 (Regular) | 22 | 27 | 81.5% |
| RAT306 · May 2024 (Regular) | 16 | 16 | 100.0% |
| RAT307 · December 2022 (Regular) | 12 | 12 | 100.0% |
| RAT307 · December 2023 (Regular) | 12 | 12 | 100.0% |
| RAT307 · June 2026 (Supplementary) | 16 | 16 | 100.0% |
| RAT307 · May 2025 (Supplementary) | 23 | 23 | 100.0% |
| RAT307 · November 2024 (Regular) | 9 | 9 | 100.0% |
| RAT307 · November 2025 (Regular) | 29 | 30 | 96.7% |
| RAT312 · January 2024 (Supplementary) | 26 | 24 | 108.3% |
| RAT312 · June 2023 (Regular) | 23 | 22 | 104.5% |
| RAT312 · May 2024 (Regular) | 24 | 23 | 104.3% |
| RAT342 · April 2025 (Regular) | 29 | 29 | 100.0% |
| RAT342 · December 2025 (Supplementary) | 21 | 19 | 110.5% |
| RAT342 · May 2024 (Regular) | 26 | 26 | 100.0% |
| RAT393 · December 2023 (Regular) | 11 | 12 | 91.7% |
| RAT401 · December 2023 (Regular) | 14 | 14 | 100.0% |
| RAT401 · May 2024 (Supplementary) | 30 | 27 | 111.1% |
| RAT401 · May 2026 (Supplementary) | 24 | 24 | 100.0% |
| RAT401 · November 2024 (Regular) | 25 | 25 | 100.0% |
| RAT401 · November 2025 (Regular) | 29 | 30 | 96.7% |
| RAT402 · August 2024 (Supplementary) | 10 | 8 | 125.0% |
| RAT402 · May 2024 (Regular) | 15 | 15 | 100.0% |
| RAT416 · May 2024 (Regular) | 0 | 30 | 0.0% |
| RAT418 · August 2024 (Supplementary) | 14 | 13 | 107.7% |
| RAT418 · May 2024 (Regular) | 21 | 21 | 100.0% |
| RAT423 · December 2023 (Regular) | 17 | 17 | 100.0% |
| RAT423 · May 2024 (Supplementary) | 12 | 12 | 100.0% |
| RAT433 · November 2025 (Regular) | 26 | 28 | 92.9% |
| RAT454 · May 2024 (Regular) | 18 | 23 | 78.3% |
| RAT473 · November 2024 (Regular) | 19 | 19 | 100.0% |
| UCEST105 · May 2025 (Regular) | 29 | 29 | 100.0% |
| UCEST206 · May 2025 (Regular) | 5 | 5 | 100.0% |
| UCHUT346 · May 2026 (Supplementary) | 6 | 22 | 27.3% |
| UCHUT347 · May 2026 (Supplementary) | 15 | 15 | 100.0% |
| UCHUT347 · November 2025 (Regular) | 17 | 18 | 94.4% |

## Checkpoint

- Last processed batch: s287-u8-0001
- Last batch file: batch-s287-u8-0001.json
- Updated at: 2026-12-29T14:34:14.791488+00:00
- Generator: SubQ Savant 1.4 (OpenCode)

## Notes

- Only schemes/branches with verified curriculum and papers can be answered;
  2016 and 2024 scheme papers are not yet in the dataset.
- Answers are AI-assisted model answers, not official KTU answer keys.
- Coverage is never rounded up: unanswered questions keep the percentage below 100.
