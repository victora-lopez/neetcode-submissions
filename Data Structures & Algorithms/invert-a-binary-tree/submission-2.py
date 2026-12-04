# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #input is an array like object
        #number of layers is log base 2 of the len of this list
        # a tree with two layers has 1 < elements <= 3
        # 3 layers: 3 < elements <= 7
        # 4: 7 < elements <= 15
        # find number of layers first would be first set
        # from there you can reverse the order so that the larger number would be the first
        # and the smallest would be last
        # 
        # this is passed as a TreeNode not a list like object
        #
        # will have to recursively traverse the tree to flip the values effectively
        # there can be at most 2^n-1 number of elements in a layer where n is the layer
        # ie 1 at first layer, 2 at second, 4 at third, etc
        # 
        # think to get to the solution it is best to look at it on a node by node basis of what
        # we are trying to perform.
        # from the parent node we are simply swapping whatever value is on the right node with the
        # left node and vice versa
        #
        # performing this at every node will invert the tree.
        #
        # keep doing this until the bottom is reached, i.e left and right nodes are both none
        #
        # do i flip the nodes if one of them are None?
        #
        # I do have to flip even if one node exists otherwise it will not be inverted
        #
        # condition to not flip is if both left and right leaves are none
        #
        # if both leaves are none go back up and then perform the same operation on the other leaf
        # 
        # this solution points to going depth first
        #
        # to write this recursively i define going down the left side by passing left side value
        # first to helper function until none is found on both ends once that is done it will 
        # return back up to its parent, perform the operation then after comes the right side 
        # call of the helper function
        #

        def invert_leaves(node) -> Bool:
            if node is None:
                return False
            left_leaf = invert_leaves(node.left)
            right_leaf = invert_leaves(node.right)
            if left_leaf or right_leaf:
                node.left, node.right = node.right, node.left
            return True


        invert_leaves(root)
        return root
        

