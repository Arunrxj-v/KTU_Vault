# Microcontrollers (ECT282) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 8051 instruction set grouped by function (data transfer, arithmetic, logic, branching) and the addressing modes that determine how operands are located in internal and external memory.

## Instruction set groups

### Data transfer group
MOV, MOVC, MOVX, PUSH, POP, XCH, XCHD.

- MOV moves a byte between registers, RAM, or SFRs, e.g., MOV A,30H.
- MOVX accesses external data memory via DPTR or R0/R1.
- MOVC reads from program memory (code) using A and DPTR/PC, used for lookup tables.
- PUSH/POP use the stack pointer.

### Arithmetic group
ADD, ADDC, SUBB, INC, DEC, MUL AB, DIV AB, DA A.

- There is no plain subtract; SUBB subtracts with borrow.
- MUL AB puts the 16-bit product in A (low) and B (high); OV is set if the product exceeds FFH.
- DIV AB divides A by B, quotient in A, remainder in B; OV is set on divide by zero.
- DA A performs decimal (BCD) adjust after addition.

### Logical group
ANL, ORL, XRL, CLR, CPL, RL, RLC, RR, RRC, SWAP.

### Branching group
JMP, SJMP, LJMP, AJMP, JZ, JNZ, JC, JNC, CJNE, DJNZ, ACALL, LCALL, RET, RETI.

**Exam tip:** DJNZ is the standard loop instruction; CJNE sets carry and enables ordered comparisons, e.g., CJNE A,#50H,NEXT.

## Addressing modes
1. **Immediate:** MOV A,#55H (the operand is in the instruction).
2. **Register:** MOV A,R3 (operand in a register).
3. **Direct:** MOV A,45H (operand at a direct RAM/SFR address).
4. **Indirect:** MOV A,@R0 (operand at the address held in R0/R1; also @DPTR for MOVX/MOVC).
5. **Indexed:** MOVC A,@A+DPTR for table access.

**Exam tip:** Bit addressing is also available: SETB P1.2, JB ACC.7,label.

## Accessing internal and external memory
- Internal RAM: direct addressing (e.g., MOV 40H,A) or indirect via @R0/@R1 (e.g., MOV @R1,A).
- Register banks: register addressing with the bank selected by PSW.
- SFRs: direct addressing only.
- External data memory: MOVX only, using DPTR (16-bit) or R0/R1 (8-bit page).
- Program memory: MOVC with @A+DPTR or @A+PC.

Example: copy a table byte:
MOV DPTR,#0200H
MOV A,#05H
MOVC A,@A+DPTR

The byte at 0205H in program memory is loaded into A.

**Exam tip:** MOVX cannot use immediate operands; always load the pointer first.

## Quick self-check
1. Which instruction multiplies two 8-bit numbers? MUL AB.
2. What does @R1 mean? Indirect addressing: the operand is at the internal RAM address contained in R1.
3. How do you read program memory at run time? MOVC A,@A+DPTR (or @A+PC).
