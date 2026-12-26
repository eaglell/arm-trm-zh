##### ​J1.4.795 S2CombineS1Device

##### J1.4.795 S2CombineS1Device

<div>

    // S2CombineS1Device()
    // ===================
    // Determine resultant Device type from combining output memory attributes
    // in stage 1 and Device attributes in stage 2
    func S2CombineS1Device(s1_device : DeviceType, s2_device : DeviceType) => DeviceType
    begin
        if s1_device == DeviceType_nGnRnE || s2_device == DeviceType_nGnRnE then
            return DeviceType_nGnRnE;
        elsif s1_device == DeviceType_nGnRE || s2_device == DeviceType_nGnRE then
            return DeviceType_nGnRE;
        elsif s1_device == DeviceType_nGRE || s2_device == DeviceType_nGRE then
            return DeviceType_nGRE;
        else
            return DeviceType_GRE;
        end;
    end;

</div>
