##### ​J1.3.237 SDFSize

##### J1.3.237 SDFSize

<div>

    // SDFSize()
    // =========
    // Returns the short-descriptor format translation granule size
    func SDFSize(sdftype : SDFType) => AddressSize
    begin
        case sdftype of
            when SDFType_SmallPage    => return 12;
            when SDFType_LargePage    => return 16;
            when SDFType_Section      => return 20;
            when SDFType_Supersection => return 24;
            otherwise                 => unreachable;
        end;
    end;

</div>
