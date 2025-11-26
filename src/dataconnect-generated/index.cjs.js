const { queryRef, executeQuery, mutationRef, executeMutation, validateArgs } = require('firebase/data-connect');

const connectorConfig = {
  connector: 'example',
  service: 'bigdata',
  location: 'us-east4'
};
exports.connectorConfig = connectorConfig;

const addNewEquipmentRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return mutationRef(dcInstance, 'AddNewEquipment', inputVars);
}
addNewEquipmentRef.operationName = 'AddNewEquipment';
exports.addNewEquipmentRef = addNewEquipmentRef;

exports.addNewEquipment = function addNewEquipment(dcOrVars, vars) {
  return executeMutation(addNewEquipmentRef(dcOrVars, vars));
};

const getCropInstancesForFieldRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return queryRef(dcInstance, 'GetCropInstancesForField', inputVars);
}
getCropInstancesForFieldRef.operationName = 'GetCropInstancesForField';
exports.getCropInstancesForFieldRef = getCropInstancesForFieldRef;

exports.getCropInstancesForField = function getCropInstancesForField(dcOrVars, vars) {
  return executeQuery(getCropInstancesForFieldRef(dcOrVars, vars));
};

const updateTaskStatusRef = (dcOrVars, vars) => {
  const { dc: dcInstance, vars: inputVars} = validateArgs(connectorConfig, dcOrVars, vars, true);
  dcInstance._useGeneratedSdk();
  return mutationRef(dcInstance, 'UpdateTaskStatus', inputVars);
}
updateTaskStatusRef.operationName = 'UpdateTaskStatus';
exports.updateTaskStatusRef = updateTaskStatusRef;

exports.updateTaskStatus = function updateTaskStatus(dcOrVars, vars) {
  return executeMutation(updateTaskStatusRef(dcOrVars, vars));
};

const listFieldsRef = (dc) => {
  const { dc: dcInstance} = validateArgs(connectorConfig, dc, undefined);
  dcInstance._useGeneratedSdk();
  return queryRef(dcInstance, 'ListFields');
}
listFieldsRef.operationName = 'ListFields';
exports.listFieldsRef = listFieldsRef;

exports.listFields = function listFields(dc) {
  return executeQuery(listFieldsRef(dc));
};
