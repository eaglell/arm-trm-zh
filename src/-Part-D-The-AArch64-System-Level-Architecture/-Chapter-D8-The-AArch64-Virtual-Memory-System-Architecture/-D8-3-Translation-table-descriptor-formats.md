#### ​D8.3 Translation table descriptor
formats

#### D8.3 Translation table descriptor formats

<div class="documents-inline-definition-list">

R <sub>HJXKZ</sub>  
<div id="hjxkz">

If an address translation stage is controlled by an Exception level that is using AArch64, then the translation table uses one of the following:

- For the VMSAv8-64 translation system, 64-bit descriptors.

- For the VMSAv9-128 translation system, 128-bit descriptors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JXLYN</sub>  
<div id="jxlyn">

A translation descriptor has one of the following formats:

- An invalid descriptor format.

- A Table descriptor format that points to the next-level translation table.

- A Block descriptor or Page descriptor format that defines the memory access properties.

- A reserved format.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KHVQT</sub>  
<div id="khvqt">

The value of descriptor bit\[0\] determines one of the following:

- If descriptor bit\[0\] is 0, then the descriptor is invalid.

- If descriptor bit\[0\] is 1, then the descriptor is valid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWMFF</sub>  
<div id="rwmff">

For 64-bit descriptors used by the VMSAv8-64 translation system, if descriptor bit\[0\] is 1, then the descriptor type is determined by one of the following values of descriptor bit\[1\]:

- For lookup levels less than lookup level 3, one of the following:

  - If bit\[1\] is 0, then the descriptor is a Block descriptor.

  - If bit\[1\] is 1, then the descriptor is a Table descriptor.

- For lookup level 3, one of the following:

  - If bit\[1\] is 0, then the descriptor is reserved, and treated as invalid.

  - If bit\[1\] is 1, then the descriptor is a Page descriptor.

<div>

| Descriptor |          | Descriptor type              | Condition             |
|------------|----------|------------------------------|-----------------------|
| bit\[0\]   | bit\[1\] |                              |                       |
| 0          | \-       | Invalid                      | \-                    |
| 1          | 0        | Block                        | Lookup level is not 3 |
|            |          | Reserved, treated as invalid | Lookup level is 3     |
|            | 1        | Table                        | Lookup level is not 3 |
|            |          | Page                         | Lookup level is 3     |

Table D8-48 Determination of descriptor type, VMSAv8-64 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BPTPZ</sub>  
<div id="bptpz">

For 128-bit descriptors used by the VMSAv9-128 translation system, if descriptor bit\[0\] is 1, then the descriptor type is determined by the sum of the current lookup level and the descriptor SKL field in descriptor bits\[110:109\], as follows:

- If the sum is less than 3, then one of the following:

  - If a table of the resulting size is permitted, then a Table descriptor.

  - If a table of the resulting size is not permitted, then an Invalid descriptor.

- If the sum is equal to 3, then one of the following:

  - If a block of the resulting size is permitted at the resulting level, then a Block or Page descriptor.

  - If a block of the resulting size is not permitted at the resulting level, then an Invalid descriptor.

- If the sum is greater than 3, then an Invalid descriptor.

<div>

| Descriptor bit\[0\] | Current lookup level + descriptor SKL field | Descriptor type | Condition                   |
|---------------------|---------------------------------------------|-----------------|-----------------------------|
| 0                   | \-                                          | Invalid         | \-                          |
| 1                   | Less than 3                                 | Table           | Table size is permitted     |
|                     |                                             | Invalid         | Table size is not permitted |
|                     | Equal to 3                                  | Block or Page   | Block size is permitted     |
|                     |                                             | Invalid         | Block size is not permitted |
|                     | Greater than 3                              | Invalid         | \-                          |

Table D8-49 Determination of descriptor type, VMSAv9-128 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CQGPJ</sub>  
<div id="cqgpj">

For Table descriptors, if the Effective value of the SKL field is 0, then the next-level table address is one of the following:

- For a level -2 Table descriptor, the base address of a level -1 table.

- For a level -1 Table descriptor, the base address of a level 0 table.

- For a level 0 Table descriptor, the base address of a level 1 table.

- For a level 1 Table descriptor, the base address of a level 2 table.

- For a level 2 Table descriptor, the base address of a level 3 table.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FRLRB</sub>  
<div id="frlrb">

For Table descriptors, the next-level table address is one of the following:

- For the EL1&0 stage 1 translation regimes, if EL2 is enabled, then the IPA of the target table.

- For all other translation regimes, the PA of the target table.

</div>

</div>
