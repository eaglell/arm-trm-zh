##### ​C6.2.513 YIELD

##### C6.2.513 YIELD

Yield

This instruction is a hint instruction. Software with a multithreading capability can use a `YIELD` instruction to indicate to the PE that it is performing a task, for example a spin-lock, that could be swapped out to improve overall system performance. The PE can use this hint to suspend and resume multiple software threads if it supports the capability.

For more information about the recommended use of this instruction, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-3-The-YIELD-instruction?lang=en#beihadbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-3-The-YIELD-instruction?lang=en#beihadbi">The YIELD instruction</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a435?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a435" />

</div>

###### Encoding

<div>

    YIELD

</div>

###### Decode for this encoding

    // Empty.

###### Operation

<div>

    Hint_Yield();

</div>
