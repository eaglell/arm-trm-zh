##### ​J1.4.800 S2MemTagType

##### J1.4.800 S2MemTagType

<div>

    // S2MemTagType()
    // ==============
    // Determine whether the combined output memory attributes of stage 1 and
    // stage 2 indicate tagged memory
    readonly func S2MemTagType(s2_memattrs : MemoryAttributes, s1_tagtype : MemTagType) => MemTagType
    begin
        if !IsFeatureImplemented(FEAT_MTE2) then
            return MemTag_Untagged;
        end;
        if s1_tagtype == MemTag_AllocationTagged && IsTaggableMemAttr(s2_memattrs) then
            return MemTag_AllocationTagged;
        end;
        // Return what stage 1 asked for if we can, otherwise Untagged.
        if s1_tagtype != MemTag_AllocationTagged then
            return s1_tagtype;
        end;
        return MemTag_Untagged;
    end;

</div>
