##### ​D24.2.236
ZCR_EL3, SVE Control Register (EL3)

##### D24.2.236 ZCR_EL3, SVE Control Register (EL3)

The ZCR_EL3 characteristics are:

Purpose  
This register controls aspects of SVE visible at all Exception levels.

<!-- -->

Configuration  
This register is present only when FEAT_SVE is implemented. Otherwise, direct accesses to ZCR_EL3 are <span class="small">UNDEFINED</span>.

This register has no effect when FEAT_SME is implemented and the PE is in Streaming SVE mode.

<!-- -->

Attributes  
ZCR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_zcr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad69?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad69" />

</div>

<span id="field_aarch64_zcr_el3_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_zcr_el3_fieldset_0_len">LEN, bits \[3:0\]</span>  
Requests an Effective Non-streaming SVE vector length at EL3 of (LEN+1)\*128 bits.

The Non-streaming SVE vector length can be any power of two from 128 bits to 2048 bits inclusive. An implementation can support a subset of the architecturally permitted lengths. An implementation is required to support all lengths that are powers of two, from 128 bits up to its maximum implemented Non-streaming SVE vector length.

When FEAT_SME is not implemented, or the PE is not in Streaming SVE mode, the Effective SVE vector length (VL) is equal to the Effective Non-streaming SVE vector length.

When FEAT_SME is implemented and the PE is in Streaming SVE mode, VL is equal to the Effective Streaming SVE vector length. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-191-SMCR-EL3--SME-Control-Register--EL3-?lang=en#reg_aarch64_smcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-191-SMCR-EL3--SME-Control-Register--EL3-?lang=en#reg_aarch64_smcr_el3">SMCR_EL3</a>.

All values of this field are allocated request encodings. A value that does not correspond to an implemented length is not reserved.

For all purposes other than returning the result of a direct read of ZCR_EL3, the PE selects the highest supported Non-streaming SVE vector length that is less than or equal to the requested length.

An indirect read of ZCR_EL3.LEN appears to occur in program order relative to a direct write of the same register, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ZCR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ZCR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().EZ == '0' then
            AArch64_SystemAccessTrap(EL3, 0x19);
        else
            X{64}(t) = DirectReadZCR_EL3();
        end;
    end;

###### `MSR ZCR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().EZ == '0' then
            AArch64_SystemAccessTrap(EL3, 0x19);
        else
            DirectWriteZCR_EL3(X{64}(t));
        end;
    end;
