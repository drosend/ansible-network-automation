# This filter is used to make a continue range of vlans from a list of vlans where gaps are separated by a dash, and continuous vlans are separated by a comma.
def range_format(vlan_list):
    vlan_list = sorted(set(vlan_list))
    ranges = []
    for vlan in vlan_list:
        if not ranges or vlan > ranges[-1][-1] + 1:
            ranges.append([vlan, vlan])
        else:
            ranges[-1][1] = vlan
    return ','.join(['-'.join(map(str, r)) if r[0] != r[1] else str(r[0]) for r in ranges])

class FilterModule:
    def filters(self):
        return {'range_format': range_format}
