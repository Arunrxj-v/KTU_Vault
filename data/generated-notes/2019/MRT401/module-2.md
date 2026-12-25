# Advanced Automation Systems (MRT401) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers group technology (GT) and cellular manufacturing: how similar parts are grouped into families, how machines are grouped into cells, and what benefits and objectives justify the rearrangement of a plant into cells.

## Group technology
Group technology is the philosophy that similar parts should be processed similarly. It exploits design and manufacturing similarities to reduce variety and improve efficiency.

Key points:
- Parts are grouped into **part families** by shape, size, material or process route.
- Benefits: reduced set-up time, shorter lead time, less material handling, simpler planning, improved quality through learning.
- It is the basis of cellular manufacturing and computer-aided process planning.

**Past KTU question:** Explain group technology. List the application of group technology.

Applications: design retrieval and standardization, process planning, cell layout, machine selection, cost estimation and tooling commonality.

## Part families and production flow analysis
A **part family** is a collection of parts sharing common manufacturing characteristics. **Production flow analysis (PFA)** identifies families by analysing the actual process routes (operation sequences) of parts, rather than their geometry.

**Past KTU question:** What is production flow analysis?

Methods of grouping parts into families:
- **Visual (manual) inspection:** simple but subjective.
- **Classification and coding:** a code describes shape, size, material, process.
- **Production flow analysis:** clusters parts by machine route.
- **Clustering algorithms / similarity coefficients:** matrix-based grouping.

**Past KTU question:** What are the three methods for solving the problem of grouping parts into part families?

**Exam tip:** emphasize that PFA uses routing data, while classification and coding uses design attributes.

## Machine cells
A **machine cell** is a group of machines dedicated to a part family. Types of machine cells include:
- **Single machine cell:** one machine handles the family.
- **Group machine cell with manual handling:** several machines, parts moved by operators.
- **Group machine cell with semi-integrated handling:** conveyor or robot assists.
- **Fully integrated cell (FMC):** automatic handling and control, often with CNC machines.

**Past KTU question:** Classify the types of machine cell in cellular manufacturing.

**Exam tip:** order the cell types by increasing automation and cost.

## Cellular manufacturing
Cellular manufacturing arranges machines into cells that produce a family of parts from start to finish, giving flow-shop efficiency with job-shop flexibility.

Objectives when implementing cellular manufacturing:
- Reduce material handling and lead time.
- Reduce set-up time and work-in-progress.
- Improve quality and accountability.
- Simplify production planning and control.
- Improve operator ownership and teamwork.

**Past KTU question:** What are the objectives when implementing cellular manufacturing?

Advantages:
- Shorter throughput time and lower inventory.
- Reduced transport and queueing.
- Clearer responsibility and easier quality control.
- Better use of small machines.

**Past KTU question:** List down the advantages of cellular manufacturing.

Key challenges:
- Part routing outside the cell ("exceptional elements").
- Machine duplication cost and lower machine utilization.
- Cells must be balanced and may need rearrangement when the product mix changes.

## Lean and Agile manufacturing
- **Lean manufacturing:** waste elimination, just-in-time, pull (Kanban), continuous improvement, respect for people. Goals: minimal inventory, short lead time, high quality.
- **Agile manufacturing:** rapid response to change and customization, virtual organizations, flexible capacity, customer focus.

**Past KTU question:** Compare Lean and Agile manufacturing.

Key differences: Lean optimizes existing processes for efficiency; Agile emphasizes responsiveness and adaptability to volatile demand. They are complementary: lean provides the discipline, agile provides the flexibility.

**Exam tip:** present the comparison as a table: focus, inventory, market assumption, key tools.

## Quick self-check
1. What is a part family? Answer: a set of parts with common design or manufacturing characteristics.
2. What does PFA use to group parts? Answer: process route/operation sequence data.
3. Name two advantages of cellular manufacturing. Answer: shorter lead time and lower work-in-progress.
