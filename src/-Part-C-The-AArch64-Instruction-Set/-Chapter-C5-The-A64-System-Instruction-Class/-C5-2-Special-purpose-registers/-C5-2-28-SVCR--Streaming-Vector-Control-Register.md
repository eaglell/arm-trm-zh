##### ​C5.2.28
SVCR, Streaming Vector Control Register

##### C5.2.28 SVCR, Streaming Vector Control Register

The SVCR characteristics are:

Purpose  
Allows access to the Streaming SVE mode in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.SM, and the SME storage enable in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.ZA.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SVCR are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
SVCR is a 64-bit register.

###### Field descriptions

<div id="aarch64_svcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab31?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab31" />

</div>

<span id="field_aarch64_svcr_fieldset_0_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_svcr_fieldset_0_za">ZA, bit \[1\]</span>  
Access to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.ZA, SME storage enable.

When this storage is disabled, execution of an instruction which can access it is trapped. The exception is reported using an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.{EC, SMTC} value of {`0x1D`, `0x3`}.

The possible values of this bit are:

<table>
<thead>
<tr class="header">
<th><strong>ZA</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>SME ZA storage and, if implemented, ZT0 storage are invalid and not accessible.</p>
<p>This control causes execution at any Exception level of instructions that can access this storage to be trapped.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>SME ZA storage and, if implemented, ZT0 storage are valid and accessible.</p>
<p>This control does not cause execution of any instructions to be trapped.</p></td>
</tr>
</tbody>
</table>

When a write to SVCR.ZA changes the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.ZA from 0 to 1, all implemented bits of the storage are set to zero.

Changes to this field do not have an effect on the SVE vector and predicate registers and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.

A direct or indirect read of ZA appears to occur in program order relative to a direct write of SVCR, and to `MSR SVCRZA` and `MSR SVCRSMZA` instructions, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.ZA resets to `'0'`.

<!-- -->

<span id="field_aarch64_svcr_fieldset_0_sm">SM, bit \[0\]</span>  
Access to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.SM, Streaming SVE mode.

When the PE is in Streaming SVE mode, the Streaming SVE vector length (SVL) applies to SVE instructions, and execution at any Exception level of an instruction which is illegal in that mode is trapped. The exception is reported using an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.{EC, SMTC} value of {`0x1D`, `0x1`}.

When the PE is not in Streaming SVE mode, the SVE vector length (VL) applies to SVE instructions, and execution at any Exception level of an instruction which is only legal in that mode is trapped. The exception is reported using an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.{EC, SMTC} value of {`0x1D`, `0x2`}.

The possible values of this bit are:

| **SM** | **Meaning**                          |
|--------|--------------------------------------|
| `'0'`  | The PE is not in Streaming SVE mode. |
| `'1'`  | The PE is in Streaming SVE mode.     |

When a write to SVCR.SM changes the value of PSTATE.SM, the following applies:

- When changed from 0 to 1, an entry to Streaming SVE mode is performed.
- When changed from 1 to 0, an exit from Streaming SVE mode is performed.
- All implemented bits of the SVE registers Z0-Z31, P0-P15, and FFR in the new mode are set to zero.
- All bits in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> are set to zero.
- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> in the new mode is set to `0x0000`\_0000_0800_009f, in which all cumulative status bits are set to 1.

Changes to this field do not have an effect on SME ZA storage or, if implemented, ZT0 storage.

A direct or indirect read of SM appears to occur in program order relative to a direct write of SVCR, and to `MSR SVCRSM` and `MSR SVCRSMZA` instructions, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.SM resets to `'0'`.

###### Accessing SVCR

SVCR is read/write and can be accessed from any Exception level.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SVCR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CPACR_EL1().SMEN != '11' then
            AArch64_SystemAccessTraptoEL1orEL2(0x1D);
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().SMEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            X{64}(t) = SVCR();
        end;
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            X{64}(t) = SVCR();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            X{64}(t) = SVCR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            X{64}(t) = SVCR();
        end;
    end;

###### `MSR SVCR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CPACR_EL1().SMEN != '11' then
            AArch64_SystemAccessTraptoEL1orEL2(0x1D);
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().SMEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            SVCR() = X{64}(t);
        end;
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            SVCR() = X{64}(t);
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        else
            SVCR() = X{64}(t);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            SVCR() = X{64}(t);
        end;
    end;

###### `MSR SVCRSM, #<imm>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'001x'` | `'011'` |

###### `MSR SVCRZA, #<imm>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'010x'` | `'011'` |

###### `MSR SVCRSMZA, #<imm>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'011x'` | `'011'` |
