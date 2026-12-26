##### ​D5.3.38 Instrumentation Packet

##### D5.3.38 Instrumentation Packet

Purpose  
Indicates an Instrumentation element.

Configurations  
When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ite" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ite">FEAT_ITE</a> is implemented.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-53 Instrumentation Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0d0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0d0" alt="Instrumentation Packet" />

</div>

###### Field descriptions

EL  
Exception level at which the corresponding <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys">TRCIT</a> instruction was executed.

The encoding for this field is POD.

<div>

| EL     | Description |
|--------|-------------|
| `0b00` | EL0.        |
| `0b01` | EL1.        |
| `0b10` | EL2.        |
| `0b11` | EL3.        |

</div>

VALUE  
Value provided in Xn of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys">TRCIT</a> instruction.

The encoding for this field is POD.

###### Element sequence

This packet encodes the following sequence:

1.  Instrumentation element.
