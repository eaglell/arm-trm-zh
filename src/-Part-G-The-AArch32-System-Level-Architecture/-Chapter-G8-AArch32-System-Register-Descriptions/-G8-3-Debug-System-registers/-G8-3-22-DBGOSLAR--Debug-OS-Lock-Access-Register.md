##### ​G8.3.22
DBGOSLAR, Debug OS Lock Access Register

##### G8.3.22 DBGOSLAR, Debug OS Lock Access Register

The DBGOSLAR characteristics are:

Purpose  
Provides a lock for the debug registers. The OS Lock also disables some debug exceptions and debug events.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGOSLAR are <span class="small">UNDEFINED</span>.

The OS Lock can also be locked or unlocked using the AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1">OSLAR_EL1</a> and External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-53-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_ext_oslar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-53-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_ext_oslar_el1">OSLAR_EL1</a>.

<!-- -->

Attributes  
DBGOSLAR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgoslar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4d7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4d7" />

</div>

<span id="field_aarch32_dbgoslar_fieldset_0_osla">OSLA, bits \[31:0\]</span>  
OS Lock Access. Writing the value `0xC5ACCE55` to the DBGOSLAR sets the OS Lock to 1. Writing any other value sets the OS Lock to 0.

Use <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr">DBGOSLSR</a>.OSLK to check the current status of the lock.

###### Accessing DBGOSLAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `'0000'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDOSA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDOSA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGOSLAR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGOSLAR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDBGOSLAR(R(t));
    end;
