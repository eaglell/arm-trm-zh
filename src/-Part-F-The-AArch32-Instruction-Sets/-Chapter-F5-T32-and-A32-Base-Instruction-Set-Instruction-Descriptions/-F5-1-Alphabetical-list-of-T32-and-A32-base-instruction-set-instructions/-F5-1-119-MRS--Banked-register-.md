##### ​F5.1.119 MRS (Banked register)

##### F5.1.119 MRS (Banked register)

Move Banked or Special register to general-purpose register

Move to Register from Banked or Special register moves the value from the Banked general-purpose register or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb">Saved Program Status Registers (SPSRs)</a> of the specified mode, or the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>, to a general-purpose register.

`MRS` (Banked register) is <span class="small">UNPREDICTABLE</span> if executed in User mode.

When EL3 is using AArch64, if an MRS (Banked register) instruction that is executed in a Secure EL1 mode would access SPSR_mon, SP_mon, or LR_mon, it is trapped to EL3.

The effect of using an `MRS` (Banked register) instruction with a register argument that is not valid for the current mode is <span class="small">UNPREDICTABLE</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-2-Usage-restrictions-on-the-banked-register-transfer-instructions?lang=en#chdfdjda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-2-Usage-restrictions-on-the-banked-register-transfer-instructions?lang=en#chdfdjda">Usage restrictions on the Banked register transfer instructions</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89afc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89afc" />

</div>

###### Encoding

<div>

    MRS{<c>}{<q>}  <Rd>, <banked_reg>

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let read_spsr : boolean = (R == ‘1’);
    if d == 15 then UnpredictableProcedure(); end;
    let SYSm : bits(5) = M::M1;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f2b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f2b" />

</div>

###### Encoding

<div>

    MRS{<c>}{<q>}  <Rd>, <banked_reg>

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let read_spsr : boolean = (R == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 then UnpredictableProcedure(); end;
    let SYSm : bits(5) = M::M1;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mrs_br_c__5">​</a> <a href="" id="isa_mrs_br_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mrs_br_qw_option">​</a> <a href="" id="isa_mrs_br_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mrs_br_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<banked_reg\>  
<a href="" id="isa_mrs_br_banked_reg_option">​</a>

Is the name of the banked register to be transferred to or from, encoded in “R:M:M1”:

| **R** | **M** | **M1** | **\<banked_reg\>** |
|-------|-------|--------|--------------------|
| `0`   | `0`   | `0000` | `R8_usr`           |
| `0`   | `0`   | `0001` | `R9_usr`           |
| `0`   | `0`   | `0010` | `R10_usr`          |
| `0`   | `0`   | `0011` | `R11_usr`          |
| `0`   | `0`   | `0100` | `R12_usr`          |
| `0`   | `0`   | `0101` | `SP_usr`           |
| `0`   | `0`   | `0110` | `LR_usr`           |
| `0`   | `0`   | `0111` | `UNPREDICTABLE`    |
| `0`   | `0`   | `1000` | `R8_fiq`           |
| `0`   | `0`   | `1001` | `R9_fiq`           |
| `0`   | `0`   | `1010` | `R10_fiq`          |
| `0`   | `0`   | `1011` | `R11_fiq`          |
| `0`   | `0`   | `1100` | `R12_fiq`          |
| `0`   | `0`   | `1101` | `SP_fiq`           |
| `0`   | `0`   | `1110` | `LR_fiq`           |
| `0`   | `0`   | `1111` | `UNPREDICTABLE`    |
| `0`   | `1`   | `0000` | `LR_irq`           |
| `0`   | `1`   | `0001` | `SP_irq`           |
| `0`   | `1`   | `0010` | `LR_svc`           |
| `0`   | `1`   | `0011` | `SP_svc`           |
| `0`   | `1`   | `0100` | `LR_abt`           |
| `0`   | `1`   | `0101` | `SP_abt`           |
| `0`   | `1`   | `0110` | `LR_und`           |
| `0`   | `1`   | `0111` | `SP_und`           |
| `0`   | `1`   | `10xx` | `UNPREDICTABLE`    |
| `0`   | `1`   | `1100` | `LR_mon`           |
| `0`   | `1`   | `1101` | `SP_mon`           |
| `0`   | `1`   | `1110` | `ELR_hyp`          |
| `0`   | `1`   | `1111` | `SP_hyp`           |
| `1`   | `0`   | `0xxx` | `UNPREDICTABLE`    |
| `1`   | `0`   | `10xx` | `UNPREDICTABLE`    |
| `1`   | `0`   | `110x` | `UNPREDICTABLE`    |
| `1`   | `0`   | `1110` | `SPSR_fiq`         |
| `1`   | `0`   | `1111` | `UNPREDICTABLE`    |
| `1`   | `1`   | `0000` | `SPSR_irq`         |
| `1`   | `1`   | `0001` | `UNPREDICTABLE`    |
| `1`   | `1`   | `0010` | `SPSR_svc`         |
| `1`   | `1`   | `0011` | `UNPREDICTABLE`    |
| `1`   | `1`   | `0100` | `SPSR_abt`         |
| `1`   | `1`   | `0101` | `UNPREDICTABLE`    |
| `1`   | `1`   | `0110` | `SPSR_und`         |
| `1`   | `1`   | `0111` | `UNPREDICTABLE`    |
| `1`   | `1`   | `10xx` | `UNPREDICTABLE`    |
| `1`   | `1`   | `1100` | `SPSR_mon`         |
| `1`   | `1`   | `1101` | `UNPREDICTABLE`    |
| `1`   | `1`   | `1110` | `SPSR_hyp`         |
| `1`   | `1`   | `1111` | `UNPREDICTABLE`    |

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL0 then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_BankedRegister);
            case c of
                when Constraint_UNDEF =>
                    Undefined();
                when Constraint_NOP =>
                    ExecuteAsNOP();
                when Constraint_UNKNOWN =>
                    R(d) = ARBITRARY : bits(32);
            end;
        else
            let mode : bits(5) = PSTATE.M;
            if read_spsr then
                // Check for CONSTRAINED UNPREDICTABLE cases
                var valid : boolean;
                var c : Constraint = Constraint_NONE;
                (valid, c)   = SPSRaccessValid(SYSm, mode);
                if valid then
                    case SYSm of
                        when ‘01110’ => R(d) = SPSR_fiq()[31:0];
                        when ‘10000’ => R(d) = SPSR_irq()[31:0];
                        when ‘10010’ => R(d) = SPSR_svc()[31:0];
                        when ‘10100’ => R(d) = SPSR_abt()[31:0];
                        when ‘10110’ => R(d) = SPSR_und()[31:0];
                        when ‘11100’ =>
                            if !ELUsingAArch32(EL3) then AArch64_MonitorModeTrap(); end;
                            R(d) = SPSR_mon();
                        when ‘11110’ => R(d) = SPSR_hyp()[31:0];
                    end;
                else
                    case c of
                        when Constraint_UNDEF =>
                            Undefined();
                        when Constraint_NOP =>
                            ExecuteAsNOP();
                        when Constraint_UNKNOWN =>
                            R(d) = ARBITRARY : bits(32);
                        when Constraint_ANYREG =>
                            R(d) = ReadAnyAllocatedSPSR();
                    end;
                end;
            else
                // Check for CONSTRAINED UNPREDICTABLE cases
                var valid : boolean;
                var c : Constraint = Constraint_NONE;
                (valid, c)   = BankedRegisterAccessValid(SYSm, mode);
                if valid then
                    case SYSm of
                        when ‘00xxx’ =>                        // Access the User mode registers
                            let m : integer = UInt(SYSm[2:0]) + 8;
                            R(d) = Rmode(m,M32_User);
                        when ‘01xxx’ =>                        // Access the FIQ mode registers
                            let m : integer = UInt(SYSm[2:0]) + 8;
                            R(d) = Rmode(m,M32_FIQ);
                        when ‘1000x’ =>                        // Access the IRQ mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            R(d) = Rmode(m,M32_IRQ);
                        when ‘1001x’ =>                        // Access the Supervisor mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            R(d) = Rmode(m,M32_Svc);
                        when ‘1010x’ =>                         // Access the Abort mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            R(d) = Rmode(m,M32_Abort);
                        when ‘1011x’ =>                         // Access the Undefined mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            R(d) = Rmode(m,M32_Undef);
                        when ‘1110x’ =>                        // Access Monitor registers
                            if !ELUsingAArch32(EL3) then AArch64_MonitorModeTrap(); end;
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            R(d) = Rmode(m,M32_Monitor);
                        when ‘11110’ =>                        // Access ELR_hyp register
                            R(d) = ELR_hyp();
                        when ‘11111’ =>                        // Access SP_hyp register
                            R(d) = Rmode(13,M32_Hyp);
                    end;
                else
                    case c of
                        when Constraint_UNDEF =>
                            Undefined();
                        when Constraint_NOP =>
                            ExecuteAsNOP();
                        when Constraint_UNKNOWN =>
                            R(d) = ARBITRARY :bits(32);
                        when Constraint_ANYREG =>
                            R(d) = ReadAnyAllocatedRegister();
                    end;
                end;
            end;
        end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.EL == EL0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.
