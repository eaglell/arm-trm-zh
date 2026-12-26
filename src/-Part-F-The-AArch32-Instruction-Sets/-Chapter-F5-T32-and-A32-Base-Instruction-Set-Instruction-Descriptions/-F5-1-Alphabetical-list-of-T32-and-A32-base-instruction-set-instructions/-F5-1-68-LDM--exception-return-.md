##### ​F5.1.68 LDM (exception return)

##### F5.1.68 LDM (exception return)

Load Multiple (exception return) loads multiple registers from consecutive memory locations using an address from a base register. The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb">SPSR</a> of the current mode is copied to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja">CPSR</a>. An address adjusted by the size of the data loaded can optionally be written back to the base register.

The registers loaded include the PC. The word loaded for the PC is treated as an address and a branch occurs to that address.

The PE checks the encoding that is copied to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja">CPSR</a> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.

Load Multiple (exception return) is:

- <span class="small">UNDEFINED</span> in Hyp mode.
- <span class="small">UNPREDICTABLE</span> in debug state, and in User mode and System mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a038?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a038" />

</div>

###### Encoding

<div>

    LDM{<amode>}{<c>}{<q>}  <Rn>{!}, <registers_with_pc>^

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(15) = register_list;
    let wback : boolean = (W == ‘1’);
    let increment : boolean = (U == ‘1’);
    let wordhigher : boolean = (P == U);
    if n == 15 then UnpredictableProcedure(); end;
    if wback && registers[n] == ‘1’ then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && registers<n> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all the loads using the specified addressing mode and the content of the register being written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during the execution of this instruction, the base address might be corrupted so that the instruction cannot be repeated.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<amode\>  
<a href="" id="isa_ldm_e_amode__2">​</a>

is one of:

DA  
Decrement After. The consecutive memory addresses end at the address in the base register. Encoded as P = 0, U = 0.

FA  
Full Ascending. For this instruction, a synonym for `DA`.

DB  
Decrement Before. The consecutive memory addresses end one word below the address in the base register. Encoded as P = 1, U = 0.

EA  
Empty Ascending. For this instruction, a synonym for `DB`.

IA  
Increment After. The consecutive memory addresses start at the address in the base register. This is the default. Encoded as P = 0, U = 1.

FD  
Full Descending. For this instruction, a synonym for `IA`.

IB  
Increment Before. The consecutive memory addresses start one word above the address in the base register. Encoded as P = 1, U = 1.

ED  
Empty Descending. For this instruction, a synonym for `IB`.

<!-- -->

\<c\>  
<a href="" id="isa_ldm_e_c__5">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldm_e_qw_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldm_e_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

!  
<a href="" id="isa_ldm_e_bang_choice">​</a>

The address adjusted by the size of the data loaded is written back to the base register. If specified, it is encoded in the “W” field as 1, otherwise this field defaults to 0.

<!-- -->

\<registers_with_pc\>  
<a href="" id="isa_ldm_e_registers__9">​</a>

Is a list of one or more registers, separated by commas and surrounded by { and }. It specifies the set of registers to be loaded. The registers are loaded with the lowest-numbered register from the lowest memory address, through to the highest-numbered register from the highest memory address. The PC must be specified in the register list, and the instruction causes a branch to the address (data) loaded into the PC. See also <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg">Encoding of lists of general-purpose registers and the PC</a>.

Instructions with similar syntax but without the PC included in the registers list are described in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-69-LDM--User-registers-?lang=en#isa_ldm_u" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-69-LDM--User-registers-?lang=en#isa_ldm_u">LDM (User registers)</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL2 then
            Undefined();
        elsif PSTATE.M IN {M32_User,M32_System} then
            UnpredictableProcedure();                        // UNDEFINED or NOP
        else
            let length : integer = 4*BitCount(registers) + 4;
            var address : bits(32) = if increment then R(n) else R(n)-length;
            if wordhigher then address = address+4; end;
            var data : bits(32);
            for i = 0 to 14 do
                if registers[i] == ‘1’ then
                    if i != n then
                        R(i) = MemS{32}(address);
                    else
                        data = MemS{32}(address);
                    end;
                    address = address + 4;
                end;
            end;
            let new_pc_value : bits(32) = MemS{32}(address);
            if wback && registers[n] == ‘1’ then
                R(n) = ARBITRARY : bits(32);
            end;
            if wback && registers[n] == ‘0’ then
                R(n) = if increment then R(n)+length else R(n)-length;
            end;
            if !wback && registers[n] == ‘1’ then
                R(n) = data;
            end;
            AArch32_ExceptionReturn(new_pc_value, SPSR_curr());
        end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.M IN {M32_User,M32_System}`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
