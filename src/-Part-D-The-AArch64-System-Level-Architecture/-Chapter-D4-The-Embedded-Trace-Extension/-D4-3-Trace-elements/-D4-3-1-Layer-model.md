##### ​D4.3.1 Layer model

##### D4.3.1 Layer model

<div class="documents-inline-definition-list">

I <sub>XMFJT</sub>  
<div id="xmfjt">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> is based on a layer model. Each layer deals with a unique aspect of tracing the PE.

<div id="fig_mdfig_layer_model_compression_decompression" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-4 Layer model for compression and decompression</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad32?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad32" alt="Layer model for compression and decompression" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GLPQZ</sub>  
<div id="glpqz">

Transport Layer

The transport layer either provides either:

- A path off chip.

- A path to a memory buffer for trace to be stored.

Layer 1

Layer 1 provides compression by:

- Grouping trace elements together to form packets.

- Removing trace elements that can be implied.

- Compression against previous values.

- Leading zero compression.

- Reordering of trace elements.

Layer 2

Layer 2 provides:

- Speculation resolution.

Layer 3

At layer 3:

- PE behavior is converted into trace elements.

- Compression is achieved by removing the trace elements which can be predicted using the program image:

  - Direct branch target addresses.

  - Return stack optimization.

- Knowledge of the application is required in order to decompress. Processes that modify the instruction opcodes require additional information to allow debugging.

</div>

</div>
