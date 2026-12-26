##### ​D4.5.8
Speculation resolution

##### D4.5.8 Speculation resolution

<div class="documents-inline-definition-list">

I <sub>RKYCD</sub>  
<div id="rkycd">

The trace unit implements a maximum speculation depth, that is, the maximum permitted number of *P0 elements* that can be speculative at any instance. TRCIDR8.MAXSPEC indicates the <span class="small">IMPLEMENTATION DEFINED</span> maximum speculation depth.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GLQPL</sub>  
<div id="glqpl">

The trace unit never outputs more speculative *P0 elements* than the maximum speculation depth.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KCFGW</sub>  
<div id="kcfgw">

If a trace unit is not exposed to any speculative execution, then Arm recommends that the trace unit implements a maximum speculation depth of zero, and in this case:

- *Cancel elements* are not generated.

- *Commit elements* are generated after each *P0 element*, causing each *P0 element* to be immediately resolved when it is generated. The instruction trace protocol implicitly generates these *Commit elements* for each *P0 element*, meaning that explicit Commit packets are not required.

- *Mispredict elements* are not generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QLKDL</sub>  
<div id="qlkdl">

The ETE architecture defines *Commit element* and *Cancel elements* to allow the speculation of the *P0 elements* to be resolved by the trace analyzer. The trace unit is required to calculate the number of *P0 elements* which are committed or canceled. There are many methods by which these numbers can be calculated, but in the generic case the trace unit can use the following mathematical procedure.

The PE can speculatively indicate blocks of instructions to the trace unit. Each block of instructions is given a tag where *tag* belongs to 0…*m* and *m* is the number of rewind points supported by the PE.

The number of instructions per block can be random from the set *N* and there is a maximum of one *P0 instruction* per block. The order in which the tags are used can be random, but a tag cannot be reused until the previous block with that tag has been resolved, canceled or merged.

This procedure generates a transform from the potentially random sequence of core tags to a more usable space. The transform T evolves over time as the tags are reused and provides the mapping onto the new space,

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a24c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a24c" />

</div>

</div>

c<sub>i</sub> is the mapping for core tag *i*.

c<sub>i</sub> belongs to 0…*q*, where *q* is greater than *m*.

</div>

</div>

###### D4.5.8.1 Initialization

<div class="documents-inline-definition-list">

I <sub>HRDQL</sub>  
<div id="hrdql">

To perform the necessary calculations, the trace unit tracks the transform of the last resolved block. γ<sub>t</sub> is the last committed indicator. The algorithm is initialized at *t=0* to

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af20?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af20" />

</div>

</div>

</div>

</div>

###### D4.5.8.2 New block operation

<div class="documents-inline-definition-list">

I <sub>SMGSG</sub>  
<div id="smgsg">

The sequence of the numbers in the transformed space, x<sub>t</sub>, is defined by the following equation:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a229?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a229" />

</div>

</div>

</div>

</div>

###### D4.5.8.3 Resolved operation

<div class="documents-inline-definition-list">

I <sub>BJFLR</sub>  
<div id="bjflr">

The PE can resolve one or more blocks in an atomic operation. This is performed by indicating the youngest block’s tag to be resolved, and by inference all older blocks.

The number required by the *Commit element* is calculated by

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a28?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a28" />

</div>

</div>

The state of the transform is updated by

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b026?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b026" />

</div>

</div>

where *l* is the *youngest block’s tag*.

</div>

</div>

###### D4.5.8.4 Cancel operation

<div class="documents-inline-definition-list">

I <sub>HJYQH</sub>  
<div id="hjyqh">

The PE can cancel one or more blocks in an atomic operation. This is performed by indicating the oldest block to be canceled.

The number required by the *Cancel element* is calculated by

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89eed?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89eed" />

</div>

</div>

The state of the transform is updated by

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a655?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a655" />

</div>

</div>

where *r* is the *oldest block’s tag*.

</div>

</div>
