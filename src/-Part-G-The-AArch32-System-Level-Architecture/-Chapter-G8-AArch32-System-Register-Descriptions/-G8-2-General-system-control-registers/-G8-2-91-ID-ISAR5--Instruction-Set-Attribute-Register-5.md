##### ​G8.2.91
ID_ISAR5, Instruction Set Attribute Register 5

##### G8.2.91 ID_ISAR5, Instruction Set Attribute Register 5

The ID_ISAR5 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR5 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR5 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR5 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar5_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89942?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89942" />

</div>

<span id="field_aarch32_id_isar5_fieldset_0_vcma">VCMA, bits \[31:28\]</span>  
Indicates AArch32 support for complex number addition and multiplication where numbers are stored in vectors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VCMA** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'0000'` | The `VCMLA` and `VCADD` instructions are not implemented in AArch32. |
| `'0001'` | The `VCMLA` and `VCADD` instructions are implemented in AArch32.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_fcma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_fcma">FEAT_FCMA</a> implements the functionality identified by `'0001'`.

From Armv8.3, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_rdm">RDM, bits \[27:24\]</span>  
Indicates support for the `VQRDMLAH` and `VQRDMLSH` instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RDM**  | **Meaning**                                            |
|----------|--------------------------------------------------------|
| `'0000'` | No `VQRDMLAH` and `VQRDMLSH` instructions implemented. |
| `'0001'` | `VQRDMLAH` and `VQRDMLSH` instructions implemented.    |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_rdm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_rdm">FEAT_RDM</a> implements the functionality identified by the value `'0001'`.

From Armv8.1, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_reserved">Bits \[23:20\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_crc32">CRC32, bits \[19:16\]</span>  
Indicates support for the CRC32 instructions `CRC32B`, `CRC32H`, `CRC32W`, `CRC32CB`, `CRC32CH`, and `CRC32CW` in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CRC32** | **Meaning**                                 |
|-----------|---------------------------------------------|
| `'0000'`  | CRC32 instructions are not implemented.     |
| `'0001'`  | The specified instructions are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_crc32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_crc32">FEAT_CRC32</a> implements the functionality identified by the value `'0001'`.

From Armv8.1, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_sha2">SHA2, bits \[15:12\]</span>  
Indicates support for the SHA2 instructions `SHA256H`, `SHA256H2`, `SHA256SU0`, and `SHA256SU1` in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SHA2** | **Meaning**                                 |
|----------|---------------------------------------------|
| `'0000'` | No SHA2 instructions implemented.           |
| `'0001'` | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_sha1">SHA1, bits \[11:8\]</span>  
Indicates support for the SHA1 instructions `SHA1C`, `SHA1P`, `SHA1M`, `SHA1H`, `SHA1SU0`, and `SHA1SU1` in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SHA1** | **Meaning**                                 |
|----------|---------------------------------------------|
| `'0000'` | No SHA1 instructions implemented.           |
| `'0001'` | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_aes">AES, bits \[7:4\]</span>  
Indicates support for the AES instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AES**  | **Meaning**                                                                                  |
|----------|----------------------------------------------------------------------------------------------|
| `'0000'` | No AES instructions implemented.                                                             |
| `'0001'` | `AESE`, `AESD`, `AESMC`, and `AESIMC` implemented.                                           |
| `'0010'` | As for `'0001'`, plus `VMULL` (polynomial) instructions operating on 64-bit data quantities. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar5_fieldset_0_sevl">SEVL, bits \[3:0\]</span>  
Indicates support for the `SEVL` instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SEVL** | **Meaning**                                |
|----------|--------------------------------------------|
| `'0000'` | `SEVL` is implemented as a NOP.            |
| `'0001'` | `SEVL` is implemented as Send Event Local. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

###### Accessing ID_ISAR5

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'101'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_ISAR5();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR5();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR5();
    end;
