##### ​J1.4.794 S2CombineS1AttrHints

##### J1.4.794 S2CombineS1AttrHints

<div>

    // S2CombineS1AttrHints()
    // ======================
    // Determine resultant Normal memory cacheability and allocation hints from
    // combining stage 1 Normal memory attributes and stage 2 cacheability attributes.
    func S2CombineS1AttrHints(s1_attrhints : MemAttrHints, s2_attrhints : MemAttrHints) => MemAttrHints
    begin
        var attrhints : MemAttrHints;
        if s1_attrhints.attrs == MemAttr_NC || s2_attrhints.attrs == MemAttr_NC then
            attrhints.attrs = MemAttr_NC;
        elsif s1_attrhints.attrs == MemAttr_WT || s2_attrhints.attrs == MemAttr_WT then
            attrhints.attrs = MemAttr_WT;
        else
            attrhints.attrs = MemAttr_WB;
        end;
        // Stage 2 does not assign any allocation hints
        // Instead, they are inherited from stage 1
        if attrhints.attrs != MemAttr_NC then
            attrhints.hints     = s1_attrhints.hints;
            attrhints.transient = s1_attrhints.transient;
        end;
        return attrhints;
    end;

</div>
