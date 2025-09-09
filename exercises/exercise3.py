from typing import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """
        l1_reversed = list(reversed([str(val.val) for val in l1]))
        l2_reversed = list(reversed([str(val.val) for val in l2]))

        str_l1 = "".join(l1_reversed)
        str_l2 = "".join(l2_reversed)

        int_l1 = int(str_l1)
        int_l2 = int(str_l2)

        result = int_l1 + int_l2

        result_str= str(result)

        return list(reversed([int(num) for num in result_str]))
        """
        lista_1= []
        lista_2=[]
        current_node = l1.__dict__
        current_node2 = l2.__dict__

        while True:
            lista_1.append(current_node["val"])
            if current_node["next"] is None:
                break
            current_node = current_node["next"].__dict__             
            
        while True:
            lista_2.append(current_node2["val"])
            if current_node2["next"] is None:
                break
            current_node2 = current_node2["next"].__dict__             
        
        l1_reversed = list(reversed([str(val) for val in lista_1]))
        l2_reversed = list(reversed([str(val) for val in lista_2]))

        str_l1 = "".join(l1_reversed)
        str_l2 = "".join(l2_reversed)

        int_l1 = int(str_l1)
        int_l2 = int(str_l2)

        result = int_l1 + int_l2

        result_str= str(result)

        lista_enviar =list(reversed([int(num) for num in result_str]))
        
        
        """
        nodo_principal = ListNode()
        i = 0
        while i < len(lista_enviar):
            if i == len(lista_enviar)-1:
                nodo_principal.val = ListNode(lista_enviar[i])
                break
                
            nodo_principal.val = ListNode(lista_enviar[i])
            nodo_principal.next = ListNode(lista_enviar[i+1])
            print(nodo_principal.__dict__)
            nodo_principal.next
            print(nodo_principal.__dict__)
            i+=1

        return nodo_principal
        """


node_final = ListNode(3)
node_2= ListNode(4, node_final)
node_1 = ListNode(2, node_2)

l2_node_final = ListNode(4)
l2_node_2 = ListNode(6, l2_node_final)
l2_node_1 = ListNode(5, l2_node_2)


valor = Solution.addTwoNumbers(None,node_1, l2_node_1).__dict__

print(node_final)
print(type(valor))


