##### ​D24.2.222
VBAR_EL3, Vector Base Address Register (EL3)

##### D24.2.222 VBAR_EL3, Vector Base Address Register (EL3)

The VBAR_EL3 characteristics are:

Purpose  
Holds the vector base address for any exception that is taken to EL3.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to VBAR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
VBAR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vbar_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b019?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b019" />

</div>

<span id="field_aarch64_vbar_el3_fieldset_0_vba">VBA, bits \[63:11\]</span>  
Vector Base Address. Base address of the exception vectors for exceptions taken to EL3.

> #### Note
>
> If the implementation supports <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a>, then:
>
> - If tagged addresses are not being used, bits \[63:56\] of VBAR_EL3 must be 0 or else the use of the vector address will result in a recursive exception.
>
> Otherwise:
>
> If the implementation supports <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a>, then:
>
> - If tagged addresses are being used, bits \[55:52\] of VBAR_EL3 must be 0 or else the use of the vector address will result in a recursive exception.
> - If tagged addresses are not being used, bits \[63:52\] of VBAR_EL3 must be 0 or else the use of the vector address will result in a recursive exception.
>
> If the implementation does not support <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a>, then:
>
> - If tagged addresses are being used, bits \[55:48\] of VBAR_EL3 must be 0 or else the use of the vector address will result in a recursive exception.
> - If tagged addresses are not being used, bits \[63:48\] of VBAR_EL3 must be 0 or else the use of the vector address will result in a recursive exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vbar_el3_fieldset_0_reserved">Bits \[10:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing VBAR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VBAR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1100'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVBAR_EL3();
    end;

###### `MSR VBAR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1100'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().VBAR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteVBAR_EL3(X{64}(t));
        end;
    end;
