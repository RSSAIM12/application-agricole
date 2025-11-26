import { queryRef, executeQuery, mutationRef, executeMutation, validateArgs } from 'firebase/data-connect';

export const connectorConfig = {
  connector: 'example',
  service: 'bigdata',
  location: 'us-east4'
};

export const addNewEquipmentRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return mutationRef(dcInstance, 'AddNewEquipment', inputVars);
}
addNewEquipmentRef.operationName = 'AddNewEquipment';

export function addNewEquipment(dcOrVars, vars) {
  return executeMutation(addNewEquipmentRef(dcOrVars, vars));
}

export const getCropInstancesForFieldRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return queryRef(dcInstance, 'GetCropInstancesForField', inputVars);
}
getCropInstancesForFieldRef.operationName = 'GetCropInstancesForField';

export function getCropInstancesForField(dcOrVars, vars) {
  return executeQuery(getCropInstancesForFieldRef(dcOrVars, vars));
}

export const updateTaskStatusRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return mutationRef(dcInstance, 'UpdateTaskStatus', inputVars);
}
updateTaskStatusRef.operationName = 'UpdateTaskStatus';

export function updateTaskStatus(dcOrVars, vars) {
  return executeMutation(updateTaskStatusRef(dcOrVars, vars));
}

export const listFieldsRef = (dc) => {
  const { dc: dcInstance} = validateArgs(connectorConfig, dc, undefined);
  dcInstance._useGeneratedSdk();
  return queryRef(dcInstance, 'ListFields');
}
listFieldsRef.operationName = 'ListFields';

export function listFields(dc) {
  return executeQuery(listFieldsRef(dc));
}

