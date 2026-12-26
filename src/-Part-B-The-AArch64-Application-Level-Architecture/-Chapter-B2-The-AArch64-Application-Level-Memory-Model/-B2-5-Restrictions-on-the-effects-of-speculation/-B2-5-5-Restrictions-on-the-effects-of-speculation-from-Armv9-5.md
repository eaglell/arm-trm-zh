##### ​B2.5.5 Restrictions on the effects of
speculation from Armv9.5

##### B2.5.5 Restrictions on the effects of speculation from Armv9.5

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti">FEAT_BTI</a> is implemented:

- Branches predicted or executed under speculation into a Guarded Page that land on instructions other than the intended BTI instructions are also guarded against speculative execution of those instructions.
