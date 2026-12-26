#### ​D1.11 Check Feature

#### D1.11 Check Feature

<div class="documents-inline-definition-list">

I <sub>FCDFK</sub>  
<div id="fcdfk">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk">FEAT_CHK</a> provides <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> with the following properties:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> is allocated from the Hint instruction space, to allow it to be used on any PE, regardless of whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk">FEAT_CHK</a> is implemented.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> takes a value as an input where one or more bits of the input value is set to 1 to test whether the requested feature is enabled, and if the feature is enabled the relevant bit is cleared to 0. Otherwise, the bit is unchanged.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk">FEAT_CHK</a> is not implemented, the input value is unchanged, indicating the requested feature is not enabled.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> returns the state of <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-246-GCSEnabled?lang=en#asl_func_gcsenabled_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-246-GCSEnabled?lang=en#asl_func_gcsenabled_1"><code>GCSEnabled</code></a>`()`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CZRRH</sub>  
<div id="czrrh">

For the encoding allocation for <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a>, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#babdbfic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#babdbfic">op0 == <code>0b00</code>, architectural hints, barriers and CLREX, and PSTATE access</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QMQXS</sub>  
<div id="qmqxs">

Since the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> instruction is in the Hint instruction encoding space, it is effectively implemented on all PEs that support AArch64. However, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> instruction only returns a result value that is different from the input value when any of the features that are identified by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> are implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VXBTN</sub>  
<div id="vxbtn">

An example of how <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> can be used in an implementation independent manner is shown below.

> <span class="documents-figcap"> Example D1-1 Example code for using CHKFEAT </span>
>
> <div>
>
> </div>
>
>         MOV X16, #0x1           ; X16 has bit [0] set to select GCS
>         CHKFEAT X16             ; Updates X16 with the status of GCS
>         TBNZ X16, #0, skipgcs   ; Skip over GCS code if GCS is not enabled
>
>         ...                     ; GCS related code
>
>     skipgcs:

</div>

</div>
