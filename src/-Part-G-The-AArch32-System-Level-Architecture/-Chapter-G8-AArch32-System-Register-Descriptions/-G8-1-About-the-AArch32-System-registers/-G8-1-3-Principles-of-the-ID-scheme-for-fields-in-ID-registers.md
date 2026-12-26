##### ​G8.1.3 Principles of the ID scheme for
fields in ID registers

##### G8.1.3 Principles of the ID scheme for fields in ID registers

The Arm architecture specifies a number of *ID registers* that are characterized as comprising a set of 4-bit *ID fields,* Each ID field identifies the presence, and possibly the level of support for, a particular feature in an implementation of the architecture. These fields follow an architectural model that aids their use by software and provides future compatibility. This section describes that model. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdijcdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdijcdd">AArch32 ID registers to which this scheme applies</a> identifies the set of ID registers that are accessible from AArch32 state.

A small number of ID fields do not follow the scheme described in this section. In these cases, the field description states that it does not follow this scheme.

> #### Note
>
> - The ID fields described here are unlike the ones that enumerate the number of resources, such as the number of breakpoints, watchpoints, or performance monitors.
>
> - ID fields that do not follow this scheme include the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.PMUVer, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1">ID_DFR0_EL1</a>.PerfMon, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0">ID_DFR0</a>.PerfMon and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.PMUVer fields, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babiajea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babiajea">Alternative ID scheme used for the Performance Monitors Extension version</a>.
>
> - The presence of an ID field for a feature does not imply that the feature is optional.

To provide forward compatibility, software can rely on the features of these fields that are described in this section.

The ID fields, which are either signed or unsigned, use increasing numerical values to indicate increases in functionality. Therefore, if a value of `0x1` indicates the presence of some instructions, then the value `0x2` will indicate the presence of those instructions plus some additional instructions or functionality. This means software can be written in the form:

    if (value >= number) {
        // do something that relies on the value of the feature
    }

For ID fields where the value `0x0` defines that a feature is not present, the field holds an unsigned value. This covers the vast majority of such fields.

In a few cases, the architecture has been changed to permit implementations to exclude a feature that has previously been required and for which no ID field has been defined. In these cases, a new ID field is defined and:

- The field holds a signed value.

- The field value `0xF` indicates that the feature is not implemented.

- The field value `0x0` indicates that the feature is implemented.

- Software that depends on the feature can use the test:

          if value >= 0 {
              // Software features that depend on the presence of the hardware feature
          }

In some cases, it has been decided retrospectively that the increase in functionality between two consecutive numerical values is too great, and it is desirable to permit an intermediate degree of functionality, and the means to discover this. This is done by the introduction of a *fractional* field that both:

- Is referred to in the definition of the original field.

- Applies only when the original field is at the lower value of the step.

In principle, a fractional field can be used for two different fractional steps, with different meanings associated with each of these steps. For this reason, a fractional field must be interpreted in the context of the field to which it relates and the value of that field. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#ex_cacfddja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#ex_cacfddja">Example G8-1</a> shows the use of such a field.

> <span class="documents-figcap"> Example G8-1 Example of the use of a fractional field </span>
>
> <div>
>
> </div>
>
> For a field describing some class of functionality:
>
> - The value `0x1` was defined as indicating that item A is present.
>
> - The value `0x2` was defined as indicating that items B and C are present, in addition to item A.
>
> Subsequently, it might be necessary to introduce a second ID field to indicate that A and B only are present. This new field is a fractional field, and might be defined as having the value `0x1` when A and B only are present. This fractional field is valid only when the original ID field has the value `0x1`.
>
> This approach means that:
>
> - Software that depends on the test if `(value >= 0x2)` can rely on features A, B, and C being present,
>
> - Software that depends on the test `if (value >= 0x1)` can rely on feature A being present.
>
> - If new software needs to check only that features A and B are present, then it can test:
>
>           if (value >= 0x2 || (value == 0x1 && fractional_value >= 0x1)) {
>               // Software features that depend on A and B only
>           }

A fractional field uses the same approach of increasing numerical values indicating increasing functionality, and the fractional approach can also be applied recursively to fractional fields.

Unused ID fields, and fractional fields that are not applicable, are <span class="small">RES0</span> to allow their future use when features, or fractional implementation options, are added.

###### G8.1.3.1 AArch32 ID registers to which this scheme applies

- The Auxiliary Feature register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-83-ID-AFR0--Auxiliary-Feature-Register-0?lang=en#reg_aarch32_id_afr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-83-ID-AFR0--Auxiliary-Feature-Register-0?lang=en#reg_aarch32_id_afr0">ID_AFR0</a>.

- The Processor Feature registers <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-99-ID-PFR0--Processor-Feature-Register-0?lang=en#reg_aarch32_id_pfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-99-ID-PFR0--Processor-Feature-Register-0?lang=en#reg_aarch32_id_pfr0">ID_PFR0</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-100-ID-PFR1--Processor-Feature-Register-1?lang=en#reg_aarch32_id_pfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-100-ID-PFR1--Processor-Feature-Register-1?lang=en#reg_aarch32_id_pfr1">ID_PFR1</a>.

- The Debug Feature register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0">ID_DFR0</a>.

- The Memory Model Feature registers <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-93-ID-MMFR0--Memory-Model-Feature-Register-0?lang=en#reg_aarch32_id_mmfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-93-ID-MMFR0--Memory-Model-Feature-Register-0?lang=en#reg_aarch32_id_mmfr0">ID_MMFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-94-ID-MMFR1--Memory-Model-Feature-Register-1?lang=en#reg_aarch32_id_mmfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-94-ID-MMFR1--Memory-Model-Feature-Register-1?lang=en#reg_aarch32_id_mmfr1">ID_MMFR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-95-ID-MMFR2--Memory-Model-Feature-Register-2?lang=en#reg_aarch32_id_mmfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-95-ID-MMFR2--Memory-Model-Feature-Register-2?lang=en#reg_aarch32_id_mmfr2">ID_MMFR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-96-ID-MMFR3--Memory-Model-Feature-Register-3?lang=en#reg_aarch32_id_mmfr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-96-ID-MMFR3--Memory-Model-Feature-Register-3?lang=en#reg_aarch32_id_mmfr3">ID_MMFR3</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-97-ID-MMFR4--Memory-Model-Feature-Register-4?lang=en#reg_aarch32_id_mmfr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-97-ID-MMFR4--Memory-Model-Feature-Register-4?lang=en#reg_aarch32_id_mmfr4">ID_MMFR4</a>.

- The Instruction Set Attribute registers <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

- The Media and VFP Feature registers <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">Principles of the ID scheme for fields in ID registers</a> includes information about the AArch64 System registers and the memory-mapped registers to which this scheme applies.

###### G8.1.3.2 Alternative ID scheme used for the Performance Monitors Extension version

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.PMUVer, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1">ID_DFR0_EL1</a>.PerfMon, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0">ID_DFR0</a>.PerfMon, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.PMUVer fields, which identify the version of the Performance Monitors Extension, do not follow the standard ID scheme. Software must treat these fields as follows:

- The value `0xF` indicates that the Arm-architected Performance Monitors Extension is not implemented.

- If the field value is not `0xF` the field is treated as an unsigned value, as described for the standard ID scheme.

This means that software that depends on the implementation of a particular version of the Arm Performance Monitors Extension must be written in the form:

        if (value != 0xF and value >= number) {
            // do something that relies on version 'number' of the feature
        }

For these fields, Arm deprecates use of the value `0xF` in new implementations.
