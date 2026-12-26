##### ​I5.5.15
AMDEVAFF, Activity Monitors Device Affinity Register

##### I5.5.15 AMDEVAFF, Activity Monitors Device Affinity Register

The AMDEVAFF characteristics are:

Purpose  
Copy of the PE <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a> register that allows a debugger to determine which PE in a multiprocessor system the AMU component relates to.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMDEVAFF is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented, FEAT_AMU_EXT64 is implemented, and FEAT_AMU_PIDR is implemented. Otherwise, direct accesses to AMDEVAFF are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMDEVAFF is a 64-bit register.

###### Field descriptions

<div id="amu_amdevaff_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a811?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a811" />

</div>

<span id="field_amu_amdevaff_fieldset_0_reserved">Bits \[63:40\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_aff3">Aff3, bits \[39:32\]</span>  
Affinity level 3. See the description of Aff0 for more information.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_AMU_AMDEVAFF_fieldset_0_Reserved">Bit \[31\]</span>  
Reserved, RAO/WI.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_u">U, bit \[30\]</span>  
Indicates a Uniprocessor system, as distinct from PE 0 in a multiprocessor system.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **U** | **Meaning**                                   |
|-------|-----------------------------------------------|
| `'0'` | Processor is part of a multiprocessor system. |
| `'1'` | Processor is part of a uniprocessor system.   |

Access to this field is RO.

<!-- -->

Bits \[29:25\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_mt">MT, bit \[24\]</span>  
Indicates whether the lowest level of affinity consists of logical PEs that are implemented using an interdependent approach, such as multithreading. See the description of Aff0 for more information about affinity levels.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MT** | **Meaning**                                                                                                                             |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is largely independent. |
| `'1'`  | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is very interdependent. |

> #### Note
>
> This field does not indicate that multithreading is implemented and does not indicate that PEs with different affinity level 0 values, and the same values for affinity level 1 and higher are implemented.

Access to this field is RO.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_aff2">Aff2, bits \[23:16\]</span>  
Affinity level 2. See the description of Aff0 for more information.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_aff1">Aff1, bits \[15:8\]</span>  
Affinity level 1. See the description of Aff0 for more information.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_amu_amdevaff_fieldset_0_aff0">Aff0, bits \[7:0\]</span>  
Affinity level 0. The value of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-114-MPIDR--Multiprocessor-Affinity-Register?lang=en#reg_aarch32_mpidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-114-MPIDR--Multiprocessor-Affinity-Register?lang=en#reg_aarch32_mpidr">MPIDR</a>.{Aff2, Aff1, Aff0} or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a>.{Aff3, Aff2, Aff1, Aff0} set of fields of each PE must be unique within the system as a whole.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing AMDEVAFF

Accesses to this register use the following encodings:

Accessible at offset `0xFA8` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
