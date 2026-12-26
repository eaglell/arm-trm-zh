##### ​B1.3.2 SVE use of PSTATE N, Z, C, and V
Condition flags

##### B1.3.2 SVE use of PSTATE N, Z, C, and V Condition flags

<div class="documents-inline-definition-list">

I <sub>WYXLS</sub>  
<div id="wyxls">

This section describes the SVE-specific use of PSTATE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YZYCQ</sub>  
<div id="yzycq">

PSTATE N, Z, C and V condition flags can be updated by any of the following:

- An SVE instruction that generates a predicate result and updates the PSTATE N, Z, C and V Condition flags based on the value of the result.

- An SVE instruction that updates the PSTATE N, Z, C and V Condition flags based on the value in its predicate source register or FFR:

  - PTEST.

  - RDFFRS (predicated).

- An SVE instruction that updates the PSTATE N, Z, C and V Condition flags based on the values in its general-purpose source registers:

  - CTERMEQ.

  - CTERMNE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TPXTF</sub>  
<div id="tpxtf">

When setting the PSTATE N, Z, C and V Condition flags for SVE predicated flag-setting instructions, the instruction's *Governing predicate* determines which predicate elements are considered Active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QJBRW</sub>  
<div id="qjbrw">

When setting the PSTATE N, Z, C and V Condition flags for SVE unpredicated flag-setting instructions, all predicate elements are considered Active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZMRXC</sub>  
<div id="zmrxc">

Unless otherwise specified in an instruction description, the SVE flag-setting instructions update the PSTATE N, Z, C and V Condition flags as follows:

<div>

| Flag | SVE Name | SVE interpretation                                                       |
|------|----------|--------------------------------------------------------------------------|
| N    | First    | Set to 1 if the *First active element* was TRUE, otherwise cleared to 0. |
| Z    | None     | Cleared to 0 if any *Active element* was TRUE, otherwise set to 1.       |
| C    | Not last | Cleared to 0 if the *Last active element* was TRUE, otherwise set to 1.  |
| V    | \-       | Cleared to 0.                                                            |

</div>

</div>

</div>
