##### ​F5.1.120 MSR (Banked register)

##### F5.1.120 MSR (Banked register)

Move general-purpose register to Banked or Special register

Move to Banked or Special register from general-purpose register moves the value of a general-purpose register to the Banked general-purpose register or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb">Saved Program Status Registers (SPSRs)</a> of the specified mode, or to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>.

`MSR` (Banked register) is <span class="small">UNPREDICTABLE</span> if executed in User mode.

When EL3 is using AArch64, if an MSR (Banked register) instruction that is executed in a Secure EL1 mode would access SPSR_mon, SP_mon, or LR_mon, it is trapped to EL3.

The effect of using an `MSR` (Banked register) instruction with a register argument that is not valid for the current mode is <span class="small">UNPREDICTABLE</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-2-Usage-restrictions-on-the-banked-register-transfer-instructions?lang=en#chdfdjda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-2-Usage-restrictions-on-the-banked-register-transfer-instructions?lang=en#chdfdjda">Usage restrictions on the Banked register transfer instructions</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a494?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a494" />

</div>

###### Encoding

<div>

    MSR{<c>}{<q>}  <banked_reg>, <Rn>

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let write_spsr : boolean = (R == ‘1’);
    if n == 15 then UnpredictableProcedure(); end;
    let SYSm : bits(5) = M::M1;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a996?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a996" />

</div>

###### Encoding

<div>

    MSR{<c>}{<q>}  <banked_reg>, <Rn>

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let write_spsr : boolean = (R == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if n == 15 then UnpredictableProcedure(); end;
    let SYSm : bits(5) = M::M1;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_msr_br_c__5">​</a> <a href="" id="isa_msr_br_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_msr_br_qw_option">​</a> <a href="" id="isa_msr_br_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<banked_reg\>  
<a href="" id="isa_msr_br_banked_reg_option">​</a>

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

<!-- -->

\<Rn\>  
<a href="" id="isa_msr_br_rn__8">​</a>

Is the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL0 then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_BankedRegister);
            case c of
                when Constraint_UNDEF =>
                    Undefined();
                when Constraint_NOP, Constraint_UNKNOWN =>
                    ExecuteAsNOP();
            end;
        else
            let mode : bits(5) = PSTATE.M;
            if write_spsr then
                // Check for CONSTRAINED UNPREDICTABLE cases
                var valid : boolean;
                var c : Constraint = Constraint_NONE;
                (valid, c)   = SPSRaccessValid(SYSm, mode);
                if valid then
                    case SYSm of
                        when ‘01110’ => SPSR_fiq()[31:0] = R(n);
                        when ‘10000’ => SPSR_irq()[31:0] = R(n);
                        when ‘10010’ => SPSR_svc()[31:0] = R(n);
                        when ‘10100’ => SPSR_abt()[31:0] = R(n);
                        when ‘10110’ => SPSR_und()[31:0] = R(n);
                        when ‘11100’ =>
                            if !ELUsingAArch32(EL3) then AArch64_MonitorModeTrap(); end;
                            SPSR_mon()[31:0] = R(n);
                        when ‘11110’ => SPSR_hyp()[31:0] = R(n);
                    end;
                else
                    case c of
                        when Constraint_UNDEF =>
                            Undefined();
                        when Constraint_NOP, Constraint_UNKNOWN =>
                            ExecuteAsNOP();
                        when Constraint_ANYREG =>
                            WriteAnyAllocatedSPSR(R(n));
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
                            Rmode(m,M32_User) = R(n);
                        when ‘01xxx’ =>                        // Access the FIQ mode registers
                            let m : integer = UInt(SYSm[2:0]) + 8;
                            Rmode(m,M32_FIQ) = R(n);
                        when ‘1000x’ =>                        // Access the IRQ mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            Rmode(m,M32_IRQ) = R(n);
                        when ‘1001x’ =>                        // Access the Supervisor mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            Rmode(m,M32_Svc) = R(n);
                        when ‘1010x’ =>                        // Access the Abort mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            Rmode(m,M32_Abort) = R(n);
                        when ‘1011x’ =>                        // Access the Undefined mode registers
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            Rmode(m,M32_Undef) = R(n);
                        when ‘1110x’ =>                        // Access Monitor registers
                            if !ELUsingAArch32(EL3) then AArch64_MonitorModeTrap(); end;
                            // LR when SYSm[0] == 0, otherwise SP
                            let m : integer = 14 - UInt(SYSm[0]);
                            Rmode(m,M32_Monitor) = R(n);
                        when ‘11110’ =>                        // Access ELR_hyp register
                            ELR_hyp() = R(n);
                        when ‘11111’ =>                        // Access SP_hyp register
                            Rmode(13,M32_Hyp) = R(n);
                    end;
                else
                    case c of
                        when Constraint_UNDEF =>
                            Undefined();
                        when Constraint_NOP, Constraint_UNKNOWN =>
                            ExecuteAsNOP();
                        when Constraint_ANYREG =>
                            WriteAnyAllocatedRegister(R(n));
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
