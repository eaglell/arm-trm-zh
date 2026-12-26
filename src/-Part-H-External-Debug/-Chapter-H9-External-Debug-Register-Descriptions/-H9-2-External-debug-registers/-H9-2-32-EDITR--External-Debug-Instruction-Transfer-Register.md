##### ​H9.2.32 EDITR,
External Debug Instruction Transfer Register

##### H9.2.32 EDITR, External Debug Instruction Transfer Register

The EDITR characteristics are:

Purpose  
Used in Debug state for passing instructions to the PE for execution.

<!-- -->

Configuration  
EDITR is in the Core power domain.

<!-- -->

Attributes  
EDITR is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_editr_fieldset_0">When FEAT_AA32 is implemented and UsingAArch32():</span>  
<div id="ext_editr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa02?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa02" />

</div>

<span id="field_ext_editr_fieldset_0_hw2">hw2, bits \[31:16\]</span>  
Second halfword of the T32 instruction to be executed on the PE. When EDITR contains a 16-bit T32 instruction, this field is ignored. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state?lang=en#babgecfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state?lang=en#babgecfe">‘Behavior in Debug state’</a>.

> #### Note
>
> The hw2 field is displayed on the left. This is not the usual convention for display of T32 instruction halfwords.

<span id="field_ext_editr_fieldset_0_hw1">hw1, bits \[15:0\]</span>  
First halfword of the T32 instruction to be executed on the PE.

> #### Note
>
> The hw1 field is displayed on the right. This is not the usual convention for display of T32 instruction halfwords.

<!-- -->

<span id="fieldset_ext_editr_fieldset_1">When FEAT_AA64 is implemented and !UsingAArch32():</span>  
<div id="ext_editr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac95?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac95" />

</div>

<span id="field_ext_editr_fieldset_1_a64_instruction">A64_Instruction, bits \[31:0\]</span>  
A64 instruction to be executed on the PE.

###### Accessing EDITR

If <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.ITE == 0 when the PE exits Debug state on receiving a Restart request trigger event, the behavior of any instruction issued through the ITR in Normal access mode that has not completed execution is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must do one of the following:

- It must complete execution in Debug state before the PE executes the restart sequence.
- It must complete execution in Non-debug state before the PE executes the restart sequence.
- It must be abandoned. This means that the instruction does not execute. Any registers or memory accessed by the instruction are left in an <span class="small">UNKNOWN</span> state.

EDITR ignores writes if the PE is in Non-debug state.

EDITR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x084`    | EDITR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
