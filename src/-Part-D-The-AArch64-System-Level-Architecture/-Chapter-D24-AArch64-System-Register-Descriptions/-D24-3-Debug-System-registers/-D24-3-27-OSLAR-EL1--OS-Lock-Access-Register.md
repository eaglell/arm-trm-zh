##### ​D24.3.27
OSLAR_EL1, OS Lock Access Register

##### D24.3.27 OSLAR_EL1, OS Lock Access Register

The OSLAR_EL1 characteristics are:

Purpose  
Used to lock or unlock the OS Lock.

<!-- -->

Configuration  
AArch64 System register OSLAR_EL1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-53-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_ext_oslar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-53-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_ext_oslar_el1">OSLAR_EL1[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to OSLAR_EL1 are <span class="small">UNDEFINED</span>.

The OS Lock can also be locked or unlocked using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-22-DBGOSLAR--Debug-OS-Lock-Access-Register?lang=en#reg_aarch32_dbgoslar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-22-DBGOSLAR--Debug-OS-Lock-Access-Register?lang=en#reg_aarch32_dbgoslar">DBGOSLAR</a>.

<!-- -->

Attributes  
OSLAR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_oslar_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a74e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a74e" />

</div>

<span id="field_aarch64_oslar_el1_fieldset_0_reserved">Bits \[63:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_oslar_el1_fieldset_0_oslk">OSLK, bit \[0\]</span>  
On writes to OSLAR_EL1, bit\[0\] is copied to the OS Lock.

Use <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1">OSLSR_EL1</a>.OSLK to check the current status of the lock.

###### Accessing OSLAR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MSR OSLAR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0001'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDOSA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().OSLAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDOSA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteOSLAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteOSLAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteOSLAR_EL1(X{64}(t));
    end;
