##### ​C6.2.379
SMSTART

##### C6.2.379 SMSTART

Enable access to Streaming SVE mode and SME architectural state

This instruction enables access to Streaming SVE mode and SME architectural state.

SMSTART enters Streaming SVE mode, and enables the SME ZA storage.

SMSTART SM enters Streaming SVE mode, but does not enable the SME ZA storage.

SMSTART ZA enables the SME ZA storage, but does not cause an entry to Streaming SVE mode.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### System

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897ef?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897ef" />

</div>

###### Encoding

<div>

    SMSTART  {<option>}

</div>

is equivalent to

<div>

    MSR  <pstatefield>, #1

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<option\>  
<a href="" id="isa_smstart_msr_imm_pstatefield_option__2">​</a>

Is an optional mode, encoded in “CRm\<2:1\>”:

<table>
<thead>
<tr class="header">
<th><strong>CRm&lt;2:1&gt;</strong></th>
<th><strong>&lt;option&gt;</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>00</code></p></td>
<td><p><code>RESERVED</code></p></td>
<td><ul>
<li></li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>01</code></p></td>
<td><p><code>SM</code></p></td>
<td><p>Maps to <code>&lt;pstatefield&gt;</code> SVCRSM.</p></td>
</tr>
<tr class="odd">
<td><p><code>10</code></p></td>
<td><p><code>ZA</code></p></td>
<td><p>Maps to <code>&lt;pstatefield&gt;</code> SVCRZA.</p></td>
</tr>
<tr class="even">
<td><p><code>11</code></p></td>
<td><p><code>[absent]</code></p></td>
<td><p>Maps to <code>&lt;pstatefield&gt;</code> SVCRSMZA.</p></td>
</tr>
</tbody>
</table>

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a> gives the operational pseudocode for this instruction.
